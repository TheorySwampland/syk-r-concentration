// One authorized row-62, five-step doApplyT replay. No rank or field arithmetic.
// The original active row is supplied as exactly 8901 little-endian float32s.
#define main nonic_frozen_backend_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main
#include <cstring>
#include <filesystem>

namespace RowMicro {
constexpr size_t active_columns=8901, stride=17802, source_row=62;
constexpr size_t split=4450, r1=3664, r2=722, r3=722, r4=2878;
constexpr size_t temporary_size=split-r1, required_row_mod64=48;
struct Options { std::string input,input_hash,output,prefix; };
struct Step {
    size_t number,count,source_offset,destination_offset;
    bool source_is_temp,destination_is_temp;
    const char* expression;
};
constexpr Step steps[]={
    {1,786,3664,0,false,true,"tmp[0:786] <- row[3664:4450]"},
    {2,722,4450,3664,false,false,"row[3664:4386] <- row[4450:5172]"},
    {3,722,0,4386,true,false,"row[4386:5108] <- tmp[0:722]"},
    {4,2878,5172,5108,false,false,"row[5108:7986] <- row[5172:8050]"},
    {5,64,722,7986,true,false,"row[7986:8050] <- tmp[722:786]"},
};
struct Artifact {
    std::string name,path,sha256;
    size_t count;
};
void require(bool condition,const std::string& message) {
    if(!condition)throw std::runtime_error(message);
}
void fresh(const std::string& path) {
    require(!std::filesystem::exists(path),"refusing to overwrite: "+path);
}
Options parse_options(int argc,char** argv) {
    Options a;
    for(int i=1;i<argc;++i) {
        const std::string key=argv[i];
        require(i+1<argc,"missing option value: "+key);
        const std::string value=argv[++i];
        if(key=="--input")a.input=value;
        else if(key=="--input-sha256")a.input_hash=value;
        else if(key=="--output")a.output=value;
        else if(key=="--artifact-prefix")a.prefix=value;
        else throw std::runtime_error("unknown option: "+key);
    }
    require(!a.input.empty()&&!a.output.empty()&&!a.prefix.empty(),"required path missing");
    require(a.input_hash.size()==64,"input SHA256 missing");
    fresh(a.output);
    const auto parent=std::filesystem::path(a.prefix).parent_path();
    const auto prefix=std::filesystem::path(a.prefix).filename().string();
    require(std::filesystem::is_directory(parent),"artifact parent directory missing");
    for(const auto& e:std::filesystem::directory_iterator(parent))
        require(e.path().filename().string().rfind(prefix+"-",0)!=0,
                "artifact prefix already used");
    return a;
}
std::vector<float> read_row(const Options& a) {
    static_assert(sizeof(float)==4&&std::numeric_limits<float>::is_iec559,
                  "IEEE754 float32 required");
    const uint16_t endian=1;
    require(*reinterpret_cast<const unsigned char*>(&endian)==1,
            "little-endian host required");
    std::ifstream in(a.input,std::ios::binary);
    require(bool(in),"cannot open actual row input");
    std::vector<float> row(active_columns);
    require(bool(in.read(reinterpret_cast<char*>(row.data()),row.size()*sizeof(float))),
            "short actual row input");
    require(in.peek()==std::char_traits<char>::eof()&&!in.bad(),
            "actual row input has trailing data or read error");
    Digest digest;digest.update(row.data(),row.size()*sizeof(float));
    require(digest.finish()==a.input_hash,"actual row input SHA256 mismatch");
    return row;
}
std::string array_hash(const float* data,size_t count) {
    Digest digest;digest.update(data,count*sizeof(float));return digest.finish();
}
Artifact save(const Options& a,const std::string& name,const std::vector<float>& data) {
    const auto path=a.prefix+"-"+name+".f32";
    fresh(path);
    return {name,path,write_array(path,data.data(),1,data.size(),data.size()),data.size()};
}
std::string pointer_json(const float* pointer,const float* allocation_base,
                         const float* row,const float* temp) {
    const auto address=reinterpret_cast<uintptr_t>(pointer);
    const auto root=reinterpret_cast<uintptr_t>(allocation_base);
    const auto row_address=reinterpret_cast<uintptr_t>(row);
    const auto temp_address=reinterpret_cast<uintptr_t>(temp);
    std::ostringstream out;
    out<<"{\"address_uintptr\":"<<address<<",\"address_mod64\":"<<address%64
       <<",\"row_element_offset\":";
    if(address>=row_address&&address<row_address+stride*sizeof(float))
        out<<(address-row_address)/sizeof(float);
    else out<<"null";
    out<<",\"temporary_element_offset\":";
    if(address>=temp_address&&address<temp_address+temporary_size*sizeof(float))
        out<<(address-temp_address)/sizeof(float);
    else out<<"null";
    out<<",\"row_allocation_byte_offset\":";
    if(address>=root&&address<root+(stride+16)*sizeof(float))out<<address-root;
    else out<<"null";
    out<<'}';return out.str();
}
uint32_t bits(float value) {
    uint32_t out;std::memcpy(&out,&value,sizeof(out));return out;
}
struct Mismatch {
    size_t row_count=0,temp_count=0,padding_count=0;
    size_t first_row=std::numeric_limits<size_t>::max();
    size_t first_temp=std::numeric_limits<size_t>::max();
};
Mismatch compare(const float* actual,const float* temp,
                 const std::vector<float>& expected,const std::vector<float>& expected_temp) {
    Mismatch m;
    for(size_t i=0;i<stride;++i)
        if(std::memcmp(actual+i,expected.data()+i,sizeof(float))) {
            ++m.row_count;
            if(i>=active_columns)++m.padding_count;
            m.first_row=std::min(m.first_row,i);
        }
    for(size_t i=0;i<temporary_size;++i)
        if(std::memcmp(temp+i,expected_temp.data()+i,sizeof(float))) {
            ++m.temp_count;m.first_temp=std::min(m.first_temp,i);
        }
    return m;
}
std::string step_json(const Step& step,const float* src,const float* dst,
                      const float* allocation,const float* row,const float* temp,
                      const Mismatch& mismatch,const std::vector<float>& before,
                      const std::vector<float>& temp_before,
                      const std::vector<float>& expected,
                      const std::vector<float>& temp_expected) {
    const auto src_address=reinterpret_cast<uintptr_t>(src);
    const auto dst_address=reinterpret_cast<uintptr_t>(dst);
    const auto bytes=step.count*sizeof(float);
    const bool overlap=src_address<dst_address+bytes&&dst_address<src_address+bytes;
    std::ostringstream out;
    out<<"{\"step\":"<<step.number<<",\"operator\":\"FFLAS::fassign<ModularBalanced<float>>\""
       <<",\"expression\":"<<quoted(step.expression)<<",\"length\":"<<step.count
       <<",\"source_increment\":1,\"destination_increment\":1"
       <<",\"source\":"<<pointer_json(src,allocation,row,temp)
       <<",\"destination\":"<<pointer_json(dst,allocation,row,temp)
       <<",\"source_destination_overlap\":"<<(overlap?"true":"false")
       <<",\"row_mismatch_count\":"<<mismatch.row_count
       <<",\"temporary_mismatch_count\":"<<mismatch.temp_count
       <<",\"padding_mismatch_count\":"<<mismatch.padding_count
       <<",\"passed\":"<<(!(mismatch.row_count||mismatch.temp_count)?"true":"false")
       <<",\"row_before_sha256\":"<<quoted(array_hash(before.data(),before.size()))
       <<",\"row_after_sha256\":"<<quoted(array_hash(row,stride))
       <<",\"row_expected_sha256\":"<<quoted(array_hash(expected.data(),expected.size()))
       <<",\"temporary_before_sha256\":"<<quoted(array_hash(temp_before.data(),temp_before.size()))
       <<",\"temporary_after_sha256\":"<<quoted(array_hash(temp,temporary_size))
       <<",\"temporary_expected_sha256\":"<<quoted(array_hash(temp_expected.data(),temp_expected.size()));
    if(mismatch.row_count) {
        const auto i=mismatch.first_row;
        out<<",\"first_row_mismatch\":{\"column\":"<<i<<",\"actual\":"<<row[i]
           <<",\"expected\":"<<expected[i]<<",\"actual_bits_uint32\":"<<bits(row[i])
           <<",\"expected_bits_uint32\":"<<bits(expected[i])<<'}';
    }
    if(mismatch.temp_count) {
        const auto i=mismatch.first_temp;
        out<<",\"first_temporary_mismatch\":{\"index\":"<<i<<",\"actual\":"<<temp[i]
           <<",\"expected\":"<<temp_expected[i]<<",\"actual_bits_uint32\":"<<bits(temp[i])
           <<",\"expected_bits_uint32\":"<<bits(temp_expected[i])<<'}';
    }
    out<<'}';return out.str();
}
void report(const Options& a,const std::string& status,const float* allocation,
            const float* row,const float* temp,size_t bias,const std::vector<std::string>& events,
            const std::vector<Artifact>& artifacts) {
    std::ostringstream out;
    out<<"{\"status\":"<<quoted(status)<<",\"fixture_count\":1,\"source_row\":62"
       <<",\"storage\":\"float32\",\"comparison\":\"bitwise exact\""
       <<",\"no_factorization_or_rank_called\":true,\"first_failure_stops\":true"
       <<",\"input_path\":"<<quoted(a.input)<<",\"input_sha256\":"<<quoted(a.input_hash)
       <<",\"active_columns\":8901,\"lda\":17802,\"N2\":4450"
       <<",\"R1\":3664,\"R2\":722,\"R3\":722,\"R4\":2878"
       <<",\"padding_rule\":\"synthetic zero padding; excluded from active input hash and checked unchanged\""
       <<",\"reference_rule\":\"each copy uses an immutable source snapshot from the preceding scalar reference state\""
       <<",\"row_allocation_elements\":"<<stride+16<<",\"row_bias_elements\":"<<bias
       <<",\"row_allocation\":"<<pointer_json(allocation,allocation,row,temp)
       <<",\"row_pointer\":"<<pointer_json(row,allocation,row,temp)
       <<",\"temporary_pointer\":"<<pointer_json(temp,allocation,row,temp)
       <<",\"temporary_elements\":"<<temporary_size
       <<",\"original_internal_temporary_alignment_known\":false"
       <<",\"completed_step_count\":"<<events.size()<<",\"step\":[";
    for(size_t i=0;i<events.size();++i){if(i)out<<',';out<<events[i];}
    out<<"],\"artifacts\":{";
    for(size_t i=0;i<artifacts.size();++i) {
        if(i)out<<',';
        const auto& f=artifacts[i];
        out<<quoted(f.name)<<":{\"path\":"<<quoted(f.path)<<",\"sha256\":"<<quoted(f.sha256)
           <<",\"format\":\"float32-le\",\"element_count\":"<<f.count
           <<",\"byte_count\":"<<f.count*sizeof(float)<<'}';
    }
    out<<"}}\n";write_result(a.output,out.str());
}
int run(int argc,char** argv) {
    const auto options=parse_options(argc,argv);
    const auto original=read_row(options);
    Givaro::ModularBalanced<float> field(251);
    auto deleter=[](float* p){FFLAS::fflas_delete(p);};
    std::unique_ptr<float,decltype(deleter)> allocation(
        FFLAS::fflas_new(field,stride+16),deleter);
    std::unique_ptr<float,decltype(deleter)> temporary(
        FFLAS::fflas_new(field,temporary_size),deleter);
    const auto base_mod=reinterpret_cast<uintptr_t>(allocation.get())%64;
    require(base_mod%sizeof(float)==0,"allocation is not float aligned");
    const size_t bias=((required_row_mod64+64-base_mod)%64)/sizeof(float);
    float* row=allocation.get()+bias;
    float* temp=temporary.get();
    require(reinterpret_cast<uintptr_t>(row)%64==48,"row alignment setup failed");
    require(reinterpret_cast<uintptr_t>(row+5172)%64==0
            &&reinterpret_cast<uintptr_t>(row+5108)%64==0,
            "observed overlapping move alignment setup failed");
    std::fill_n(allocation.get(),stride+16,0.0f);
    std::copy(original.begin(),original.end(),row);
    std::fill_n(temp,temporary_size,0.0f);
    std::vector<float> expected(row,row+stride),expected_temp(temp,temp+temporary_size);
    std::vector<std::string> events;
    for(const auto& step:steps) {
        const float* src=(step.source_is_temp?temp:row)+step.source_offset;
        float* dst=(step.destination_is_temp?temp:row)+step.destination_offset;
        const std::vector<float> before(row,row+stride),temp_before(temp,temp+temporary_size);
        const std::vector<float> source_before(src,src+step.count);
        const std::vector<float> destination_before(dst,dst+step.count);
        const auto& reference_source=step.source_is_temp?expected_temp:expected;
        std::vector<float> expected_operand(reference_source.begin()+step.source_offset,
                                           reference_source.begin()+step.source_offset+step.count);
        auto& reference_destination=step.destination_is_temp?expected_temp:expected;
        for(size_t i=0;i<step.count;++i)
            reference_destination[step.destination_offset+i]=expected_operand[i];
        // Exactly one native copy call per listed doApplyT step.
        FFLAS::fassign(field,step.count,src,size_t(1),dst,size_t(1));
        const auto mismatch=compare(row,temp,expected,expected_temp);
        events.push_back(step_json(step,src,dst,allocation.get(),row,temp,mismatch,
                                    before,temp_before,expected,expected_temp));
        if(mismatch.row_count||mismatch.temp_count) {
            std::vector<Artifact> files;
            files.push_back(save(options,"original-row",original));
            files.push_back(save(options,"row-before",before));
            files.push_back(save(options,"row-after",{row,row+stride}));
            files.push_back(save(options,"row-expected",expected));
            files.push_back(save(options,"temporary-before",temp_before));
            files.push_back(save(options,"temporary-after",{temp,temp+temporary_size}));
            files.push_back(save(options,"temporary-expected",expected_temp));
            files.push_back(save(options,"source-before",source_before));
            files.push_back(save(options,"source-after",{src,src+step.count}));
            files.push_back(save(options,"destination-before",destination_before));
            files.push_back(save(options,"destination-after",{dst,dst+step.count}));
            files.push_back(save(options,"destination-expected",expected_operand));
            report(options,"actual_row_copy_step_failure_located",allocation.get(),row,temp,bias,
                   events,files);
            return 0;
        }
    }
    std::vector<Artifact> files;
    files.push_back(save(options,"original-row",original));
    files.push_back(save(options,"row-after",{row,row+stride}));
    files.push_back(save(options,"row-expected",expected));
    report(options,"actual_row_copy_steps_completed_no_failure",allocation.get(),row,temp,bias,
           events,files);
    return 0;
}
} // namespace RowMicro
int main(int argc,char** argv) {
    try{return RowMicro::run(argc,argv);}
    catch(const std::exception& error) {
        std::cerr<<"nonic-copy-actual-row-micro: "<<error.what()<<'\n';return 2;
    }
}
