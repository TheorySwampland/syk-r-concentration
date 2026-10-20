#ifndef NONIC_PLUQ_OPERATOR_WRAPPER_HPP
#define NONIC_PLUQ_OPERATOR_WRAPPER_HPP
#include <cstring>

namespace NonicOperator {
namespace Trace = NonicOperatorTrace;
using Snapshot = ArithmeticSnapshot;
struct OperatorFailure {};
struct OperatorRecord {
    size_t id = 0;
    std::string name, parameters, error;
    std::vector<Snapshot> floats;
    std::map<std::string, std::vector<size_t>> integers;
    size_t mismatch_count = 0;
    size_t first_mismatch = std::numeric_limits<size_t>::max();
};
std::vector<std::string> events;
std::map<std::string, size_t> operation_counts;
std::array<size_t, 4> child_ranks{};
bool have_child_ranks = false;

bool active() {
    return Trace::context && Trace::context->stack.size() == 1;
}
void observed_child_ranks(size_t a,size_t b,size_t c,size_t d) {
    if (active()) { child_ranks = {a,b,c,d}; have_child_ranks = true; }
}
std::string pointer_json(const void* p) {
    const auto address = reinterpret_cast<uintptr_t>(p);
    const auto base = reinterpret_cast<uintptr_t>(Trace::context->root);
    const auto end = base + Trace::context->matrix_bytes;
    std::ostringstream out;
    out << "{\"address_uintptr\":" << address << ",\"address_mod64\":" << address % 64
        << ",\"root_byte_offset\":";
    if (address >= base && address < end) out << address - base;
    else out << "null";
    out << '}';
    return out.str();
}
Snapshot snapshot(const std::string& name,const float* p,size_t m,size_t n,size_t ld) {
    Trace::require(uint64_t(m)*n*sizeof(float) <= Trace::array_cap,
                   "operator snapshot exceeds three-GiB cap");
    Snapshot s{name,m,n,ld,{}};
    s.raw.resize(m*n);
    for (size_t i=0;i<m;++i) std::copy_n(p+i*ld,n,s.raw.data()+i*n);
    Trace::memory_guard();
    return s;
}
OperatorRecord begin(const std::string& name,const std::string& parameters) {
    ++operation_counts[name];
    return {events.size(),name,parameters,{}, {}, {},0,
            std::numeric_limits<size_t>::max()};
}
void mismatch(OperatorRecord& r,size_t index) {
    ++r.mismatch_count;
    r.first_mismatch = std::min(r.first_mismatch,index);
}
void compare_integer(OperatorRecord& r,const std::vector<size_t>& expected,
                     const size_t* actual) {
    for(size_t i=0;i<expected.size();++i)
        if(expected[i]!=actual[i]) mismatch(r,i);
}
void compare_matrix(OperatorRecord& r,const Snapshot& before,
                    const Snapshot& after,const Order* rows=nullptr,
                    const Order* cols=nullptr) {
    for(size_t i=0;i<before.rows;++i) for(size_t j=0;j<before.cols;++j) {
        const size_t si=rows?(*rows)[i]:i, sj=cols?(*cols)[j]:j;
        if(std::memcmp(&before.raw[si*before.cols+sj],
                       &after.raw[i*after.cols+j],sizeof(float)))
            mismatch(r,i*before.cols+j);
    }
}
std::string event_json(const OperatorRecord& r,bool passed) {
    std::ostringstream out;
    out << "{\"id\":" << r.id << ",\"operator\":" << quoted(r.name)
        << ",\"passed\":" << (passed?"true":"false")
        << ",\"parameters\":" << r.parameters
        << ",\"mismatch_count\":" << r.mismatch_count;
    if(r.first_mismatch!=std::numeric_limits<size_t>::max())
        out << ",\"first_mismatch_packed_index\":" << r.first_mismatch;
    if(!r.error.empty()) out << ",\"error\":" << quoted(r.error);
    out << '}';
    return out.str();
}
void metadata(std::ostream& out) {
    const auto& c=*Trace::context;
    out << ",\"isolation_rows\":8901,\"isolation_cols\":8901"
        << ",\"original_lda\":17802,\"root_pointer\":" << pointer_json(c.root)
        << ",\"failed_input_path\":" << quoted(c.options.failed_input)
        << ",\"failed_input_sha256\":" << quoted(c.options.failed_hash)
        << ",\"active_input_snapshot_sha256_verified\":true"
        << ",\"trace_certificate_sha256\":" << quoted(c.options.trace_hash)
        << ",\"arithmetic_header_sha256\":" << quoted(c.options.arithmetic_hash)
        << ",\"permutation_header_sha256\":" << quoted(c.options.permutation_hash)
        << ",\"native_wrapper_header_sha256\":" << quoted(c.options.native_wrapper_hash)
        << ",\"operation_count\":" << events.size()
        << ",\"operation_counts\":{";
    bool first=true;
    for(const auto& [name,count]:operation_counts) {
        if(!first)out<<',';first=false;out<<quoted(name)<<':'<<count;
    }
    out << "},\"child_ranks\":";
    if(have_child_ranks) out<<'['<<child_ranks[0]<<','<<child_ranks[1]<<','
                           <<child_ranks[2]<<','<<child_ranks[3]<<']';
    else out<<"null";
    out << ",\"operator_event\":[";
    for(size_t i=0;i<events.size();++i){if(i)out<<',';out<<events[i];}
    out << ']';
}
void finish(OperatorRecord& r) {
    const bool pass=r.mismatch_count==0 && r.error.empty();
    events.push_back(event_json(r,pass));
    Trace::memory_guard();
    if(pass)return;
    std::ostringstream stem;
    stem << Trace::context->options.prefix << "-op" << std::setw(3)
         << std::setfill('0') << r.id;
    std::vector<Trace::Artifact> files;
    for(const auto& s:r.floats)
        files.push_back(Trace::float_artifact(s.name,stem.str()+"-"+s.name+".f32",
                                             s.raw.data(),s.rows,s.cols,s.cols));
    for(const auto& [name,v]:r.integers)
        files.push_back(Trace::integer_artifact(name,stem.str()+"-"+name+".u32",v,4));
    std::ostringstream out;
    out << "{\"status\":\"exact_recursive_operator_failure_located\""
        << ",\"diagnostic_scope\":\"first_observed_failing_operator\""
        << ",\"first_failed_operator_stops_computation\":true"
        << ",\"failing_operator\":" << event_json(r,false)
        << ",\"artifacts\":{";
    for(size_t i=0;i<files.size();++i) {
        if(i)out<<',';out<<quoted(files[i].name)<<':';Trace::artifact_json(out,files[i]);
    }
    out << '}';
    Trace::common_json(out);
    out << "}\n";
    write_result(Trace::context->options.output,out.str());
    throw OperatorFailure{};
}
void arithmetic_finish(OperatorRecord& r,ArithmeticState& s) {
    if(!s.valid)r.error=s.error;
    for(const auto& p:s.probes) r.mismatch_count+=p.nonzero_count;
    if(r.mismatch_count || !r.error.empty()) {
        r.floats.push_back(std::move(s.a));r.floats.push_back(std::move(s.b));
        if(s.operation=="fgemm")r.floats.push_back(std::move(s.c));
        r.floats.push_back(std::move(s.after));
        for(size_t h=0;h<2;++h) {
            const auto& p=s.probes[h]; const std::string k=std::to_string(h);
            r.integers["probe"+k]={p.vector.begin(),p.vector.end()};
            r.integers["expected"+k]={p.expected.begin(),p.expected.end()};
            r.integers["actual"+k]={p.actual.begin(),p.actual.end()};
            r.integers["residual"+k]={p.residual.begin(),p.residual.end()};
        }
    }
    finish(r);
}
template<class Field>
void op_fgemm(const Field& f,FFLAS::FFLAS_TRANSPOSE ta,FFLAS::FFLAS_TRANSPOSE tb,
              size_t m,size_t n,size_t k,float alpha,const float* a,size_t lda,
              const float* b,size_t ldb,float beta,float* c,size_t ldc) {
    if(!active()){FFLAS::fgemm(f,ta,tb,m,n,k,alpha,a,lda,b,ldb,beta,c,ldc);return;}
    std::ostringstream q;
    q<<"{\"m\":"<<m<<",\"n\":"<<n<<",\"k\":"<<k<<",\"ta\":"<<int(ta)
     <<",\"tb\":"<<int(tb)<<",\"alpha\":"<<alpha<<",\"beta\":"<<beta
     <<",\"lda\":"<<lda<<",\"ldb\":"<<ldb<<",\"ldc\":"<<ldc
     <<",\"a\":"<<pointer_json(a)<<",\"b\":"<<pointer_json(b)
     <<",\"c\":"<<pointer_json(c)<<'}';
    auto r=begin("fgemm",q.str());
    auto s=ArithmeticState::prepare_gemm(ta,tb,m,n,k,alpha,a,lda,b,ldb,beta,c,ldc);
    if(s.valid) FFLAS::fgemm(f,ta,tb,m,n,k,alpha,a,lda,b,ldb,beta,c,ldc);
    s.check_after(c,ldc); arithmetic_finish(r,s);
}
template<class Field>
void op_ftrsm(const Field& f,FFLAS::FFLAS_SIDE side,FFLAS::FFLAS_UPLO uplo,
              FFLAS::FFLAS_TRANSPOSE trans,FFLAS::FFLAS_DIAG diag,size_t m,size_t n,
              float alpha,const float* a,size_t lda,float* b,size_t ldb) {
    if(!active()){FFLAS::ftrsm(f,side,uplo,trans,diag,m,n,alpha,a,lda,b,ldb);return;}
    std::ostringstream q;
    q<<"{\"m\":"<<m<<",\"n\":"<<n<<",\"side\":"<<int(side)<<",\"uplo\":"<<int(uplo)
     <<",\"trans\":"<<int(trans)<<",\"diag\":"<<int(diag)<<",\"alpha\":"<<alpha
     <<",\"lda\":"<<lda<<",\"ldb\":"<<ldb<<",\"a\":"<<pointer_json(a)
     <<",\"b\":"<<pointer_json(b)<<'}';
    auto r=begin("ftrsm",q.str());
    auto s=ArithmeticState::prepare_trsm(side,uplo,trans,diag,m,n,alpha,a,lda,b,ldb);
    if(s.valid) FFLAS::ftrsm(f,side,uplo,trans,diag,m,n,alpha,a,lda,b,ldb);
    s.check_after(b,ldb); arithmetic_finish(r,s);
}
template<class Field>
void op_applyP(const Field& f,FFLAS::FFLAS_SIDE side,FFLAS::FFLAS_TRANSPOSE trans,
               size_t extent,size_t ibeg,size_t iend,float* a,size_t lda,
               const size_t* p) {
    if(!active()){FFPACK::applyP(f,side,trans,extent,ibeg,iend,a,lda,p);return;}
    size_t count=iend;
    for(size_t i=ibeg;i<iend;++i)count=std::max(count,p[i]+1);
    const bool left=side==FFLAS::FflasLeft;
    const size_t m=left?count:extent,n=left?extent:count;
    std::ostringstream q;
    q<<"{\"side\":"<<int(side)<<",\"trans\":"<<int(trans)<<",\"extent\":"<<extent
     <<",\"ibeg\":"<<ibeg<<",\"iend\":"<<iend<<",\"lda\":"<<lda
     <<",\"a\":"<<pointer_json(a)<<",\"p\":"<<pointer_json(p)<<'}';
    auto r=begin("applyP",q.str());
    auto before=snapshot("matrix_before",a,m,n,lda);
    auto order=apply_order(left,trans==FFLAS::FflasTrans,count,ibeg,iend,p);
    r.integers["lapack_before"]={p,p+count};r.integers["source_order"]=order;
    FFPACK::applyP(f,side,trans,extent,ibeg,iend,a,lda,p);
    auto after=snapshot("matrix_after",a,m,n,lda);
    compare_matrix(r,before,after,left?&order:nullptr,left?nullptr:&order);
    if(r.mismatch_count){r.floats.push_back(std::move(before));r.floats.push_back(std::move(after));}
    finish(r);
}
template<class Field>
void op_fassign(const Field& f,size_t m,size_t n,const float* a,size_t lda,
                float* b,size_t ldb) {
    if(!active()){FFLAS::fassign(f,m,n,a,lda,b,ldb);return;}
    std::ostringstream q;
    q<<"{\"m\":"<<m<<",\"n\":"<<n<<",\"lda\":"<<lda<<",\"ldb\":"<<ldb
     <<",\"a\":"<<pointer_json(a)<<",\"b\":"<<pointer_json(b)
     <<",\"destination_initialization\":\"output_only_new_temporary\"}";
    auto r=begin("fassign",q.str());
    auto before=snapshot("source_before",a,m,n,lda);
    FFLAS::fassign(f,m,n,a,lda,b,ldb);
    auto after=snapshot("destination_after",b,m,n,ldb);
    compare_matrix(r,before,after);
    if(r.mismatch_count){r.floats.push_back(std::move(before));r.floats.push_back(std::move(after));}
    finish(r);
}
inline void op_compose(size_t* out,const size_t* a,const size_t* b,size_t r0,size_t n) {
    if(!active()){FFPACK::composePermutationsLLM(out,a,b,r0,n);return;}
    std::ostringstream q;q<<"{\"r\":"<<r0<<",\"n\":"<<n<<",\"a\":"<<pointer_json(a)
      <<",\"b\":"<<pointer_json(b)<<",\"out\":"<<pointer_json(out)<<'}';
    auto r=begin("composePermutationsLLM",q.str());
    r.integers["a_before"]={a,a+n};r.integers["b_before"]={b,b+n-r0};
    const auto expected=compose_llm(a,b,r0,n);
    FFPACK::composePermutationsLLM(out,a,b,r0,n);
    compare_integer(r,expected,out);
    if(r.mismatch_count){r.integers["expected"]=expected;r.integers["actual"]={out,out+n};}
    finish(r);
}
inline void op_math_to_lapack(size_t* out,const size_t* math,size_t n) {
    if(!active()){FFPACK::MathPerm2LAPACKPerm(out,math,n);return;}
    std::ostringstream q;q<<"{\"n\":"<<n<<",\"math\":"<<pointer_json(math)
      <<",\"out\":"<<pointer_json(out)<<'}';
    auto r=begin("MathPerm2LAPACKPerm",q.str());
    r.integers["math_before"]={math,math+n};r.integers["lapack_before"]={out,out+n};
    const auto expected=lapack_from_math(math,n);
    FFPACK::MathPerm2LAPACKPerm(out,math,n);
    compare_integer(r,expected,out);
    if(r.mismatch_count){r.integers["expected"]=expected;r.integers["actual"]={out,out+n};}
    finish(r);
}
template<class Field>
void op_pair(const Field& f,bool is_s,size_t* p,float* a,size_t lda,size_t m,size_t n,
             size_t split,size_t r1,size_t r2,size_t r3,size_t r4) {
    auto perm=[&](){if(is_s)FFPACK::PermApplyS(p,1,1,split,r1,r2,r3,r4);
                   else FFPACK::PermApplyT(p,1,1,split,r1,r2,r3,r4);};
    auto matrix=[&](){if(is_s)FFPACK::MatrixApplyS(f,a,lda,n,split,r1,r2,r3,r4);
                     else FFPACK::MatrixApplyT(f,a,lda,m,split,r1,r2,r3,r4);};
    if(!active()){perm();matrix();return;}
    const size_t dim=is_s?m:n;
    const auto order=is_s?order_s(dim,split,r1,r2,r3,r4):order_t(dim,split,r1,r2,r3,r4);
    std::ostringstream q;
    q<<"{\"m\":"<<m<<",\"n\":"<<n<<",\"lda\":"<<lda<<",\"split\":"<<split
     <<",\"r1\":"<<r1<<",\"r2\":"<<r2<<",\"r3\":"<<r3<<",\"r4\":"<<r4
     <<",\"a\":"<<pointer_json(a)<<",\"p\":"<<pointer_json(p)<<'}';
    auto r=begin(is_s?"PermApplyS+MatrixApplyS":"PermApplyT+MatrixApplyT",q.str());
    auto before=snapshot("matrix_before",a,m,n,lda);
    std::vector<size_t> pbefore(p,p+dim),expected(dim);
    for(size_t i=0;i<dim;++i)expected[i]=pbefore[order[i]];
    r.integers["permutation_before"]=pbefore;r.integers["source_order"]=order;
    r.integers["permutation_expected"]=expected;
    perm();compare_integer(r,expected,p);
    if(r.mismatch_count)r.error="permutation subcall failed before matrix subcall";
    else matrix();
    r.integers["permutation_after"]={p,p+dim};
    auto after=snapshot("matrix_after",a,m,n,lda);
    if(r.error.empty())compare_matrix(r,before,after,is_s?&order:nullptr,is_s?nullptr:&order);
    if(r.mismatch_count){r.floats.push_back(std::move(before));r.floats.push_back(std::move(after));}
    finish(r);
}
template<class Field>
void op_pair_s(const Field& f,size_t* p,float* a,size_t lda,size_t m,size_t n,
               size_t split,size_t r1,size_t r2,size_t r3,size_t r4) {
    op_pair(f,true,p,a,lda,m,n,split,r1,r2,r3,r4);
}
template<class Field>
void op_pair_t(const Field& f,size_t* p,float* a,size_t lda,size_t m,size_t n,
               size_t split,size_t r1,size_t r2,size_t r3,size_t r4) {
    op_pair(f,false,p,a,lda,m,n,split,r1,r2,r3,r4);
}
inline void check_coverage() {
    if(!active())return;
    const std::map<std::string,size_t> expected={
        {"fgemm",6},{"ftrsm",5},{"applyP",10},{"fassign",1},
        {"composePermutationsLLM",4},{"MathPerm2LAPACKPerm",2},
        {"PermApplyS+MatrixApplyS",1},{"PermApplyT+MatrixApplyT",1}};
    Trace::require(operation_counts==expected,"incomplete root operator coverage");
}
} // namespace NonicOperator
#endif
