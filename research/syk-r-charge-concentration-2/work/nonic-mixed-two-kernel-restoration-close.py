"""Compose closed two-kernel certificates into the existing generic bound.

    uv run --no-project python <this.py> --case <344|88>

Metadata only: no numerical process, large mathematical read/hash, factorization,
proof review, or ledger edit. Both current roots, all seven product gates and
the original H2 specified-minor identity must already be complete.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
MAIN = WORK / "nonic-mixed-two-kernel-restoration.py"
MAIN_SHA = "f909f13d159a913bb731f63cbfb4a482d2f734e106f22a0ed4a2452ac60e403c"
TERMINAL = WORK / "nonic-mixed-two-kernel-restoration-terminal-v2.py"
TERMINAL_SHA = "4930999cd40252315361312c250c666917f26860e80ea618207e3cd8aa351805"
if hashlib.sha256(MAIN.read_bytes()).hexdigest() != MAIN_SHA:
    raise RuntimeError("frozen product wrapper changed")
spec = importlib.util.spec_from_file_location("two_kernel_closed_product", MAIN)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
require, read, certificate = p.require, p.read, p.certificate
small_record, same_file, unit_path = p.small_record, p.same_file, p.unit_path


def relative(path):
    return str(unit_path(path).relative_to(UNIT))


def relabel(value):
    if isinstance(value, dict):
        result = {key: relabel(item) for key, item in value.items()}
        if isinstance(result.get("path"), str):
            candidate = Path(result["path"])
            if candidate.is_absolute() and candidate.is_relative_to(UNIT):
                result["path"] = str(candidate.relative_to(UNIT))
        return result
    if isinstance(value, list):
        return [relabel(item) for item in value]
    return value


def publish_text(path, content):
    p.fresh(path)
    partial = path.with_name(path.name + f".partial.{os.getpid()}")
    with partial.open("x") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())
    os.link(partial, path)
    partial.unlink()


def close(case):
    p.select_case(case)
    fixed = p.CONFIG[case]
    prefix = f"nonic-mixed-two-kernel-restoration-{case}"
    aggregate_path = WORK / f"{prefix}-restoration.json"
    note_path = WORK / f"{prefix}-result.md"
    p.fresh(aggregate_path, note_path)
    require(small_record(TERMINAL)["sha256"] == TERMINAL_SHA, "frozen terminal v2 source changed")
    product_path = p.paths()["report"]
    product = read(product_path)
    product_rec = small_record(product_path)
    manifest = certificate(product["preparation_manifest"])
    d = manifest["binding"]
    require(product["status"] == "saved_two_kernel_second_order_provenance_verified"
            and product["case"] == d["case"] == case and product["prime"] == d["prime"] == 251
            and product["literal_old_character"] == d["literal_old_character"] == int(case)
            and product["partner_case"] == d["partner_case"] == fixed["partner_case"]
            and product["partner_old_character"] == d["partner_old_character"] == fixed["partner_old_character"]
            and product["orbit"] == d["orbit"] == fixed["orbit"]
            and product["saved_H2_physical_provenance_established"] is True
            and product["T_full_column_rank"] == fixed["d"] and product["complete_LA_dimension"] == fixed["h"]
            and product["artifact"] == d["artifact"] and set(product["identity_evidence"]) == set(p.IDENTITY)
            and product["rank_computed"] is False and product["H2_rank_certified"] is False
            and product["orbit_restored"] is False and product["ledger_changed"] is False,
            "product collector has not closed this actual branch")
    require(product["preparation_manifest"] == small_record(p.paths()["manifest"])
            and manifest["build"]["product"]["material"]["adapter"]["sha256"] == MAIN_SHA,
            "product preparation or frozen adapter binding changed")
    roots = product["accepted_roots"]
    ka_root = certificate(roots["complete_physical_kernel"]["report"])
    kd_root = certificate(roots["complete_square_kernel"]["report"])
    rank_a, rank_d = fixed["m"] - fixed["a"], 2 * fixed["b_rank"]
    require(ka_root["status"] == "retained_singular_star_kernel_verified"
            and ka_root["verified"] is True and ka_root["physical_kernel_complete"] is True
            and ka_root["case"] == case and ka_root["literal_old_character"] == int(case)
            and ka_root["wall_dimension"] == fixed["m"] and ka_root["physical_wall_rank"] == rank_a
            and ka_root["complete_kernel_dimension"] == fixed["a"]
            and same_file(ka_root["physical_input_binding"]["K"], d["artifact"]["k"])
            and kd_root["status"] == "singular_square_complete_kernel_verified"
            and kd_root["case"] == fixed["square_root"]
            and kd_root["literal_old_character"] == fixed["partner_old_character"]
            and kd_root["B_rank"] == fixed["b_rank"] and kd_root["physical_wall_rank"] == rank_d
            and kd_root["physical_wall_nullity"] == fixed["d"]
            and same_file(kd_root["K"], d["artifact"]["kd"])
            and same_file(kd_root["physical_B"], d["artifact"]["b"]),
            "closed physical root does not match this actual kernel pair")

    source = {
        "closure_source": small_record(__file__), "product_wrapper": small_record(MAIN),
        "product_native_source": small_record(p.SOURCE), "terminal_v2_source": small_record(TERMINAL),
        "star_complete_kernel": roots["complete_physical_kernel"]["report"],
        "square_complete_kernel": roots["complete_square_kernel"]["report"],
        "product_manifest": product["preparation_manifest"], "product_collect": product_rec,
        "original_literal_manifest": d["original_manifest"], "original_first_order_metadata": d["original_residual"],
        "original_coupling_metadata": d["original_coupling"],
        "original_two_kernel_reduction": small_record(WORK / "nonic-mixed-coupling-higher-order.md"),
        "original_finite_order_reduction": small_record(WORK / "nonic-mixed-coupling-finite-order.md"),
        "accepted_minimal_contract": small_record(WORK / "nonic-mixed-restoration-plan.md"),
    }
    identities, execution = {}, {}
    for stage, evidence in product["identity_evidence"].items():
        report, native = certificate(evidence["report"]), certificate(evidence["native"])
        require(report["status"] == "saved_two_kernel_product_identity_verified"
                and report["stage"] == native.get("stage", stage) == stage
                and report["preparation_manifest"] == product["preparation_manifest"]
                and report["accepted_roots"] == roots and report["native_result"] == evidence["native"]
                and evidence["identity"] == p.IDENTITY[stage]
                and evidence["checked_entries"] == native["checked_entries"]
                and native["nonzero_residual_count"] == report["nonzero_residual_count"] == 0
                and evidence["residual"] == native["residual"]
                and p.check_result(native, d, stage, p.paths(stage)),
                f"closed {stage} evidence is not intact")
        identities[stage] = {**evidence, "nonzero_residual_count": 0}
        execution[stage] = {"native_wall_seconds": native.get("wall_seconds", native.get("total_seconds")),
                            "peak_resident_bytes": native["peak_resident_bytes"]}

    tp = WORK / f"{prefix}-terminal-v2-report.json"
    terminal = read(tp)
    tmanifest = certificate(terminal["preparation_manifest"])
    tn = certificate(terminal["native_full_residual"])
    tbound = terminal["input_binding"]
    size = fixed["minor"]
    require(terminal["status"] == "saved_physical_H2_specified_minor_verified"
            and terminal["case"] == case and terminal["orbit"] == fixed["orbit"]
            and terminal["prime"] == 251 and terminal["literal_old_character"] == int(case)
            and terminal["partner_case"] == fixed["partner_case"] and terminal["source_size"] == fixed["h"]
            and terminal["specified_minor_size"] == terminal["certified_minor_rank"] == size
            and terminal["physical_H2_rank_lower_bound"] == size and terminal["specified_minor_nonsingular"] is True
            and terminal["checked_entries"] == size * size and terminal["nonzero_residual_count"] == 0
            and tbound["parent_collect"] == product_rec and tbound["parent_manifest"] == product["preparation_manifest"]
            and tbound["identity_evidence"] == product["identity_evidence"] and tbound["accepted_roots"] == roots
            and same_file(terminal["source_H2"], d["artifact"]["h2"])
            and same_file(tmanifest["binding"]["original_coupling"], d["original_coupling"]),
            "terminal v2 does not certify the original specified minor of the closed physical H2")
    require(tn["status"] == "exact_factor_identity_verified" and tn["factorization_verified"] is True
            and tn["rank_certified_by_full_identity"] is True and tn["certified_rank"] == size
            and tn["all_entries_checked"] is True and tn["checked_entries"] == size * size
            and tn["nonzero_residual_count"] == 0 and tn["nonzero_u_diagonal_count"] == size
            and tn["source_selector_order_preserved"] is True and tn["all_expected_input_sha256_verified"] is True
            and tn["input_sha256"] == d["artifact"]["h2"]["sha256"]
            and tn["factor_sha256"] == terminal["factor"]["sha256"]
            and terminal["complete_residual_stream"] == tn["residual"], "terminal full identity is incomplete")
    for key in ("selected_rows", "selected_columns"):
        require(tn[f"{key}_sha256"] == terminal["source_selector"][key]["sha256"]
                and terminal["source_selector"][key] == tmanifest["binding"]["selector"][key],
                "terminal prescribed selector changed")
    residual_path = p.verify(tn["residual"], content=False)
    require(residual_path.stat().st_size == 0 and tn["residual"]["sha256"] == hashlib.sha256(b"").hexdigest(),
            "terminal zero residual descriptor changed")
    source.update({"H2_minor_manifest": terminal["preparation_manifest"], "H2_minor_report": small_record(tp),
                   "H2_minor_full_identity": terminal["native_full_residual"]})
    execution["terminal"] = {"combined_native_wall_seconds": terminal["combined_native_wall_seconds"],
                             "peak_resident_bytes": tn["peak_resident_bytes"]}

    old_coupling = certificate(d["original_coupling"])
    old_manifest = certificate(d["original_manifest"])
    dimension = fixed["m"] + 2 * fixed["n"]
    gain = rank_a + rank_d + 2 * fixed["d"] + size
    raw_nullity = dimension - gain
    bound = raw_nullity - fixed["incoming"]
    require(old_coupling["formal_wall_dimension"] == dimension
            and old_coupling["incoming_dimension"] == fixed["incoming"]
            and old_coupling["orbit_weight"] == fixed["weight"] and bound == 0,
            "existing formal rank/incoming arithmetic does not yield the target zero bound")
    incoming = {"rank": fixed["incoming"], "proof_recomputed": False, "proof_rechecked": False}
    if case == "88":
        prior = old_coupling["incoming_consistency"]["prior_coupling_certificate"]
        certificate(prior)
        source["accepted_actual_incoming"] = prior
        incoming.update({"source_ref": "accepted_actual_incoming",
                         "reuse": "The accepted rank-two incoming minor persists in the coefficient family; no saved incoming-coordinate identity is rerun."})
    else:
        source["original_literal_rank_implication"] = small_record(WORK / "nonic-mixed-two-kernel-344-result.md")
        incoming.update({"source_ref": "original_literal_manifest", "reuse": "Existing incoming degree-two dimension is zero."})

    v1_manifest = WORK / f"{prefix}-terminal-manifest.json"
    v1 = read(v1_manifest)
    require(v1["native_run_started"] is False
            and not (WORK / f"{prefix}-terminal-factor-launch.json").exists()
            and not (WORK / f"{prefix}-terminal-check-launch.json").exists(),
            "superseded terminal v1 unexpectedly has a numerical launch")
    shared = [Path(__file__), MAIN, p.SOURCE, TERMINAL, WORK / "nonic-mixed-two-kernel-restoration-terminal.py",
              WORK / "nonic-mixed-two-kernel-restoration-plan.md"]
    closed = sorted({relative(path) for path in WORK.glob(f"{prefix}-*") if path.is_file()}
                    | {relative(path) for path in shared} | {relative(aggregate_path), relative(note_path)})
    retained_tmp = sorted(relative(path) for path in TMP.glob(f"{prefix}-*") if path.is_file())
    result = {
        "status": f"generic_mixed_two_kernel_case{case}_cohomology_upper_bound_restored",
        "record_kind": "aggregate_of_closed_certificates", "date": "2026-10-20",
        "prime": 251, "path_base": "research unit root", "case": case, "mixed_orbit": fixed["orbit"],
        "literal_old_character": int(case), "partner_old_character": fixed["partner_old_character"],
        "partner_case": fixed["partner_case"], "perturbation_old_character": old_manifest["perturbation_old_character"],
        "orbit_weight": fixed["weight"], "source": source,
        "physical_input_binding": d["artifact"], "old_root": {
            "dimension_A": fixed["m"], "rank_A": rank_a, "complete_K_A_dimension": fixed["a"],
            "dimension_D": 2 * fixed["n"], "rank_B_D": fixed["b_rank"], "rank_D": rank_d,
            "complete_K_D_dimension": fixed["d"],
        },
        "product_identity": identities, "T_rank": fixed["d"], "complete_LA_dimension": fixed["h"],
        "H2_minor": {"source_dimension": fixed["h"], "specified_minor_size": size,
                     "checked_entries": size * size, "nonzero_residual_count": 0,
                     "rank_H2_lower_bound": size, "exact_rank_H2_claimed": False,
                     "source_selector": terminal["source_selector"], "local_factor_order": terminal["local_factor_order"],
                     "source_selector_and_local_order_distinct_roles": True,
                     "legacy_rank_or_determinant_assumed": False},
        "existing_incoming": incoming,
        "existing_structural_argument": {
            "identity": "rank >= rank A + rank D + 2 rank T + rank H2 on ker T^T",
            "compatible_residual": "K_D^T U_res = T^T L_A = 0",
            "finite_field_to_characteristic_zero": "Existing nonzero polynomial minor and generic-open argument reused.",
            "whole_family_transport": old_manifest["coefficient_transport"],
            "proof_recomputed": False, "proof_rechecked": False, "historical_numerical_claims_reused_as_proof": False,
        },
        "bound": {
            "generic_wall_rank_lower_bound": gain, "rank_lower_bound_sum": [rank_a, rank_d, 2 * fixed["d"], size],
            "formal_wall_source_dimension": dimension, "generic_raw_nullity_upper_bound": raw_nullity,
            "incoming_rank_lower_bound": fixed["incoming"], "generic_cohomology_h11_upper_bound": bound,
            "cohomology_upper_bound_identity": f"{dimension}-({rank_a}+{rank_d}+2*{fixed['d']}+{size})-{fixed['incoming']}=0",
            "orbit_weight": fixed["weight"], "weighted_cohomology_upper_bound": 0, "generic_bound_restored": True,
        },
        "execution_record": execution,
        "acceptance": "Root authorized this metadata-only closure after the linked seven gates and terminal v2 PASS; root inspects the salient native result once.",
        "superseded_terminal_v1": {"source": small_record(WORK / "nonic-mixed-two-kernel-restoration-terminal.py"),
                                   "manifest": small_record(v1_manifest), "native_run_started": False,
                                   "reason": "v1 expected source_kernel_metadata at collector top level; v2 reads the pinned preparation.binding field.",
                                   "preserved_unchanged": True},
        "closed_work_file": closed, "retained_new_tmp_file": retained_tmp,
        "old_ledger_changed": False, "historical_files_changed": False,
        "numerical_job_launched_for_aggregate": False, "raw_math_artifact_read_or_hashed_for_aggregate": False,
        "rank_recomputed_for_aggregate": False, "independent_review_performed_for_aggregate": False,
        "scope": "Only this generic mixed orbit h11 upper bound; no global completion or new independent review.",
    }
    p.publish(aggregate_path, relabel(result))
    checks = "\n".join(f"| {stage} | {entry['checked_entries']} | 0 |" for stage, entry in identities.items())
    content = rf"""# Two-kernel {case} restoration

2026-10-20。实际 pair **{case}/{fixed['partner_old_character']}** 的七条 product/retained-T gate 与原 H2 指定 minor 全恒等式均通过。由已接受的两核约化、incoming 与 whole-family transport，恢复 orbit **{fixed['orbit']}**（weight {fixed['weight']}）的泛型 \(h^{{11}}=0\)。完整来源和文件清单见 [compact aggregate]({aggregate_path.name})；本页未重算数值、未重审证明、未修改旧 ledger。

## Certificate

物理 rank 为 \(\operatorname{{rank}}A={rank_a}\)、\(\operatorname{{rank}}D={rank_d}\)，完整核维数为 {fixed['a']} 和 {fixed['d']}。保存的 \(T\) 满列秩 {fixed['d']}；保存的 \(L_A\) 经 \(T^{{\mathsf T}}L_A=0\) 与原坐标行单位阵认证，宽度 {fixed['h']}。\(U_{{\rm res}}=UL_A\)、完整 \(B_DZ=(U_{{\rm res}})_W\) 和规定符号的 H2 pairing 已逐项关闭。

| Gate | Checked entry | Nonzero residual |
| --- | ---: | ---: |
{checks}
| H2 original minor | {size * size} | 0 |

H2 只使用原 {size} 阶有序 minor：一次 safe factor 后完整检查，没有更换 minor 或重复 rank search。source selector R/C 与新 local factor P/Q 分开保留。这里只消费 rank 下界 \(\operatorname{{rank}}H_2\ge {size}\)，不新增 exact H2 rank 主张。

## Bound

\[
\operatorname{{rank}}M\ge {rank_a}+{rank_d}+2\cdot{fixed['d']}+{size}={gain},
\qquad
h^{{11}}\le {dimension}-{gain}-{fixed['incoming']}=0.
\]

incoming rank {fixed['incoming']}、模 251 witness 到特征零的非零多项式论证和 whole-family transport 均复用原已接受合同；没有重复检查旧 incoming-coordinate 数值等式。该行加权贡献为 0，旧 ledger 保持不动，由主线独立登记恢复。

## Preservation

当前 terminal 为 v2。v1 的 source、准备清单和 selector 保留且未进行数值 launch；它仅因 collector metadata 字段位置不匹配而被替代。全部新 work 与 tmp 路径在 aggregate 的 `closed_work_file`、`retained_new_tmp_file` 内精确列出。
"""
    publish_text(note_path, content)
    print(json.dumps({"status": result["status"], "restoration": str(aggregate_path), "result": str(note_path),
                      "generic_h11_upper_bound": bound, "orbit_weight": fixed["weight"],
                      "numerical_job_launched": False}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=tuple(p.CONFIG))
    close(parser.parse_args().case)
