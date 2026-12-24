#!/usr/bin/env python3
# Standalone verification script for Research PV01 / 01
# Dependencies: Python 3 standard library only (decimal, hashlib, sys)
from decimal import Decimal, ROUND_HALF_UP, getcontext
import hashlib
import sys
# ----------------------------------------------------------------------
EXPECTED_DATA_BYTES = 6090
EXPECTED_DATA_SHA256 = "42149103564b7b474f974e298ec7d062ee1b9f02ca8e6a6b6f4d6d0bd71c0361"
RAW_TRANSCRIPT = """WLD M 8280158253 0.09975934868218893 826023194
WLD S 8280214874 0.09793789037956904 810946777
ABW 108009 0.0073 = 0.0073
AFG 45047069 0.4553 = 0.4553
AGO 40215179 0.427 = 0.4283
ALB 2334281 2e-4 = 2e-4
AND 83753 1e-4 = 1e-4
ARE 11434262 0 = 0
ARG 46003734 0.00885 = 0.00885
ARM 2993355 0.0052 = 0.0052
ASM 45319 0.0011 = 0.0011
ATG 94626 0.0174 = 0.0174
AUS 27684434 0.0083 = 0.0083
AUT 9157493 0.00525 = 0.00525
AZE 10321681 0 = 0
BDI 14729157 0.72275 = 0.72525
BEL 11888588 8e-4 = 8e-4
BEN 15170419 0.1994 = 0.1994
BFA 24601700 0.39085 = 0.39085
BGD 177818044 0.038 = 0.0406
BGR 6351869 0.0089 = 0.0089
BHR 1652147 2e-4 = 2e-4
BHS 404628 0.0105 = 0.0105
BIH 3114242 0.0019 = 0.0019
BLR 9015312 0 = 0
BLZ 428644 0.0064 = 0.0064
BMU 64459 1e-4 = 1e-4
BOL 12749291 0.0216 = 0.022
BRA 213562666 0.02795 = 0.028
BRB 282724 0.01465 = 0.01465
BRN 469775 2e-4 = 2e-4
BTN 802214 0 = 0
BWA 2603388 0.18695 = 0.1859
CAF 5698984 0.7235 = 0.72645
CAN 41939012 0.0022 = 0.0022
CHE 9079037 0.00205 = 6.5e-4
CHI 168715 0.0011 = 0.0011
CHL 19945850 0.0039 = 0.0039
CHN 1402844672 0 = 0
CIV 33494346 0.15205 = 0.15435
CMR 30640817 0.25415 = 0.25515
COD 116452162 0.81645 = 0.81595
COG 6637785 0.50815 = 0.5075
COL 53936226 0.0804 = 0.08075
COM 899010 0.04515 = 0.0451
CPV 529630 0.07475 = 0.07625
CRI 5174789 0.00755 = 0.00755
CUB 10892659 0.0217 = 0.0217
CUW 155952 0.0062 = 0.0062
CYM 77196 0.0019 = 0.0019
CYP 1382334 1e-4 = 1e-4
CZE 10737599 0 = 0
DEU 82618680 0.00685 = 0.00685
DJI 1199459 0.1752 = 0.17525
DMA 65511 0.0623 = 0.0623
DNK 6010438 0.0035 = 0.0035
DOM 11609500 0.007 = 0.007
DZA 48028334 0 = 0
ECU 18444506 0.0341 = 0.0341
EGY 120101175 0.0088 = 0.00895
ERI 3682669 0.2368 = 0.2368
ESP 48753012 0.0078 = 0.0078
EST 1346087 0.003 = 0.003
ETH 138902185 0.27395 = 0.2735
FIN 5612234 0.00195 = 0.00195
FJI 937282 0.0308 = 0.03095
FRA 68722448 7e-4 = 7e-4
FRO 55792 8e-4 = 8e-4
FSM 114183 0.2334 = 0.23635
GAB 2647399 0.0478 = 0.04835
GBR 69949520 0.00335 = 0.00335
GEO 3697351 0.0318 = 0.03225
GHA 35697557 0.31935 = 0.31815
GIB 40867 2e-4 = 2e-4
GIN 15441993 0.06485 = 0.06495
GMB 2884079 0.15775 = 0.1581
GNB 2297808 0.34335 = 0.34415
GNQ 1984468 0.1069 = 0.1195
GRC 10319461 0.00495 = 0.00495
GRD 117362 0.00625 = 0.00625
GRL - - 56621 7e-4
GTM 18967978 0.08615 = 0.08615
GUM 170185 7e-4 = 7e-4
GUY 840890 0 = 0
HKG 7487520 1e-4 = 1e-4
HND 11184760 0.15115 = 0.1512
HRV 3815679 0.00245 = 0.00245
HTI 12037506 0.47775 = 0.48545
HUN 9468968 0.0071 = 0.0071
IDN 287886782 0.03445 = 0.03175
IMN 84055 0.001 = 0.001
IND 1476625576 0.0238 = 0.01395
IRL 5492480 7.5e-4 = 7.5e-4
IRN 93168497 0.02575 = 0.02515
IRQ 48007437 0.0056 = 0.00875
ISL 394370 7.5e-4 = 7.5e-4
ISR 10247303 0.00335 = 0.00335
ITA 58480376 0.00915 = 0.00915
JAM 2833403 0.01185 = 0.01185
JOR 11589532 0.002 = 0.002
JPN 122408104 0.0092 = 0.0092
KAZ 21083626 2e-4 = 2e-4
KEN 58636412 0.4038 = 0.40635
KGZ 7436154 0.01425 = 0.0143
KHM 18051219 0.0727 = 0.0727
KIR 138445 0.00555 = 0.00555
KNA 46992 0.0176 = 0.0176
KOR 51549772 6.5e-4 = 6.5e-4
KWT 5049352 6e-4 = 6e-4
LAO 7974017 0.0622 = 0.0624
LBN 5897467 0.06105 = 0.06465
LBR 5853949 0.31685 = 0.318
LBY 7539851 0.0139 = 0.0139
LCA 180488 1.5e-4 = 1.5e-4
LIE 40955 0.0012 = 0.0012
LKA 22134006 0.02655 = 0.02635
LSO 2389336 0.44935 = 0.44805
LTU 2822205 0.01065 = 0.01065
LUX 690822 7.5e-4 = 7.5e-4
LVA 1830743 0.0044 = 0.0044
MAC 679364 0 = 0
MAF 23898 0.0046 = 0.0046
MAR 38762441 0.0215 = 0.0217
MCO 38087 1e-4 = 1e-4
MDA 2340095 0.0012 = 0
MDG 33522052 0.6678 = 0.66825
MDV 531517 0 = 0
MEX 132997658 0.01615 = 0.01615
MHL 35075 0.00855 = 0.00965
MKD 1805082 0.02595 = 0.02595
MLI 25932275 0.32565 = 0.32565
MLT 575381 0.0037 = 0.0037
MMR 55184819 0.1425 = 0.1454
MNE 610662 0.01715 = 0.0172
MNG 3606837 0.0021 = 0.0021
MNP 42914 4e-4 = 4e-4
MOZ 36639851 0.81185 = 0.8158
MRT 5461319 0.07865 = 0.0805
MUS 1240727 0.004 = 0.004
MWI 22785535 0.76315 = 0.76455
MYS 36385115 0 = 0
NAM 3153246 0.2209 = 0.22245
NCL 297892 0.001 = 0.001
NER 28814878 0.51005 = 0.51005
NGA 242431832 0.39185 = 0.39295
NIC 7097329 0.0504 = 0.0504
NLD 18180244 7e-4 = 7e-4
NOR 5627029 0.0019 = 0.0019
NPL 29629410 0.01385 = 0.01385
NRU 12101 0.03165 = 0.03165
NZL 5355784 4e-4 = 4e-4
OMN 5671458 0.0013 = 0.0013
PAK 259299791 0.2208 = 0.2212
PAN 4625718 0.02725 = 0.0274
PER 34922148 0.0476 = 0.0475
PHL 117724471 0.08225 = 0.0858
PLW 17614 0.0112 = 0.0112
PNG 10947848 0.42845 = 0.4253
POL 35995136 0.00235 = 0.00235
PRI 3173878 0.0048 = 0.0048
PRK 26633691 0.0559 = 0.0559
PRT 10653484 0.004 = 0.004
PRY 7095279 0.01705 = 0.0168
PSE 5483736 0.0403 = 0.04115
PYF 283076 6e-4 = 6e-4
QAT 2968544 0 = 0
ROU 18844844 0.0061 = 0.0061
RUS 142530496 8e-4 = 8e-4
RWA 14889693 0.33075 = 0.33075
SAU 36523804 3e-4 = 3e-4
SDN 53282719 0.40225 = 0.4001
SEN 19366548 0.14735 = 0.1539
SGP 6104208 0 = 0
SLB 858288 0.4768 = 0.47365
SLE 8996745 0.32735 = 0.3297
SLV 6391253 0.0416 = 0.0416
SMR 34001 0 = 0
SOM 20305907 0.6285 = 0.6285
SRB 6493474 0.0094 = 0.00945
SSD 12436037 0.8205 = 0.84205
STP 244994 0.12615 = 0.12845
SUR 645256 0.0178 = 0.0178
SVK 5375913 0.0042 = 0.00435
SVN 2121991 0 = 0
SWE 10646958 0.00725 = 0.00725
SWZ 1269859 0.39695 = 0.39695
SXM 44447 0.0067 = 0.0067
SYC 125619 0.00655 = 0.0066
SYR 26472497 0.25065 = 0.2221
TCA 47148 0.0043 = 0.0043
TCD 21560380 0.3948 = 0.39215
TGO 9930918 0.2882 = 0.28955
THA 71559614 1e-4 = 1e-4
TJK 10978599 0.04645 = 0.046
TKM 7736632 0.0233 = 0.02215
TLS 1436923 0.4732 = 0.46995
TON 103291 0.00285 = 0.00285
TTO 1373370 0 = 0
TUN 12415138 0.00575 = 0.00575
TUR 85983224 0.0015 = 0.0015
TUV 9362 0.0058 = 0.0058
TWN 23204812 0 = 0
TZA 72563780 0.44175 = 0.4421
UGA 52761469 0.52535 = 0.49655
UKR 39535849 3.5e-4 = 3.5e-4
URY 3382537 0.0016 = 0.0016
USA 343406112 0.01015 = 0.01015
UZB 37724223 0.0212 = 0.0211
VCT 99245 0.055 = 0.055
VEN 28633711 0.0398 = 0.0398
VGB 39936 0.0113 = 0.0113
VIR 102634 0.0046 = 0.0046
VNM 102177431 0.01035 = 0.0103
VUT 342564 0.22725 = 0.2289
WSM 220528 0.01685 = 0.01685
XKX 1578910 0.0756 = 0.0756
YEM 42961653 0.74615 = 0.747
ZAF 65453084 0.17565 = 0.17645
ZMB 22521915 0.6951 = 0.69825
ZWE 17273580 0.45455 = 0.4569
"""
# ----------------------------------------------------------------------
def round_int(val):
    return int(val.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
# ----------------------------------------------------------------------
def compute_perturbation_bounds(common_rows, wld_m, wld_s, delta_str, clamp01):
    delta = Decimal(delta_str)
    wld_m_pop, wld_m_hc, wld_m_pip = wld_m
    wld_s_pop, wld_s_hc, wld_s_pip = wld_s
    wld_net_int = wld_m_pip - wld_s_pip
    ind = next(r for r in common_rows if r["iso"] == "IND")
    if clamp01:
        ind_mh_lo = max(Decimal(0), ind["m_hc"] - delta)
        ind_mh_hi = min(Decimal(1), ind["m_hc"] + delta)
        ind_sh_lo = max(Decimal(0), ind["s_hc"] - delta)
        ind_sh_hi = min(Decimal(1), ind["s_hc"] + delta)
    else:
        ind_mh_lo = ind["m_hc"] - delta
        ind_mh_hi = ind["m_hc"] + delta
        ind_sh_lo = ind["s_hc"] - delta
        ind_sh_hi = ind["s_hc"] + delta
    ind_down_min = ind["m_pop"] * ind_mh_lo - ind["s_pop"] * ind_sh_hi
    ind_down_max = ind["m_pop"] * ind_mh_hi - ind["s_pop"] * ind_sh_lo
    other_abs_min = Decimal(0)
    other_abs_max = Decimal(0)
    for r in common_rows:
        if r["iso"] == "IND":
            continue
        if clamp01:
            mh_lo = max(Decimal(0), r["m_hc"] - delta)
            mh_hi = min(Decimal(1), r["m_hc"] + delta)
            sh_lo = max(Decimal(0), r["s_hc"] - delta)
            sh_hi = min(Decimal(1), r["s_hc"] + delta)
        else:
            mh_lo = r["m_hc"] - delta
            mh_hi = r["m_hc"] + delta
            sh_lo = r["s_hc"] - delta
            sh_hi = r["s_hc"] + delta
        d_lo = r["m_pop"] * mh_lo - r["s_pop"] * sh_hi
        d_hi = r["m_pop"] * mh_hi - r["s_pop"] * sh_lo
        other_abs_max += max(abs(d_lo), abs(d_hi))
        if d_lo <= 0 <= d_hi:
            other_abs_min += Decimal(0)
        else:
            other_abs_min += min(abs(d_lo), abs(d_hi))
    r1_min = ind_down_min / wld_net_int
    r1_max = ind_down_max / wld_net_int
    wld_down_max = wld_m_pop * (wld_m_hc + delta) - wld_s_pop * (wld_s_hc - delta)
    wld_down_min = wld_m_pop * (wld_m_hc - delta) - wld_s_pop * (wld_s_hc + delta)
    r1_wfloat_min = ind_down_min / wld_down_max
    r1_wfloat_max = ind_down_max / wld_down_min
    r2_min = ind_down_min / (ind_down_min + other_abs_max)
    r2_max = ind_down_max / (ind_down_max + other_abs_min)
    return {
        "delta": delta_str,
        "clamp01": clamp01,
        "ind_down_min": ind_down_min,
        "ind_down_max": ind_down_max,
        "other_abs_min": other_abs_min,
        "other_abs_max": other_abs_max,
        "r1_min": r1_min,
        "r1_max": r1_max,
        "r1_wfloat_min": r1_wfloat_min,
        "r1_wfloat_max": r1_wfloat_max,
        "r2_min": r2_min,
        "r2_max": r2_max,
    }
# ----------------------------------------------------------------------
def main():
    getcontext().prec = 50
    raw_bytes = RAW_TRANSCRIPT.encode("utf-8")
    actual_len = len(raw_bytes)
    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
    if actual_len != EXPECTED_DATA_BYTES or actual_sha != EXPECTED_DATA_SHA256:
        sys.stderr.write("FATAL: Embedded transcript integrity check failed!\n")
        sys.exit(1)
    lines = RAW_TRANSCRIPT.splitlines()
    wm = lines[0].split()
    ws = lines[1].split()
    wld_m = (Decimal(wm[2]), Decimal(wm[3]), Decimal(wm[4]))
    wld_s = (Decimal(ws[2]), Decimal(ws[3]), Decimal(ws[4]))
    wld_m_pop, wld_m_hc, wld_m_pip = wld_m
    wld_s_pop, wld_s_hc, wld_s_pip = wld_s
    rows = []
    for line in lines[2:]:
        p = line.split()
        iso = p[0]
        m_pop = None if p[1] == "-" else Decimal(p[1])
        m_hc = None if p[2] == "-" else Decimal(p[2])
        if p[3] == "=":
            s_pop = m_pop
        elif p[3] == "-":
            s_pop = None
        else:
            s_pop = Decimal(p[3])
        s_hc = None if p[4] == "-" else Decimal(p[4])
        m_poor = None if m_pop is None else m_pop * m_hc
        s_poor = None if s_pop is None else s_pop * s_hc
        down_rev = None if (m_poor is None or s_poor is None) else (m_poor - s_poor)
        chg_sm = None if down_rev is None else (s_poor - m_poor)
        rows.append({
            "iso": iso,
            "m_pop": m_pop,
            "m_hc": m_hc,
            "m_poor": m_poor,
            "s_pop": s_pop,
            "s_hc": s_hc,
            "s_poor": s_poor,
            "down_rev": down_rev,
            "chg_sm": chg_sm,
        })
    march_rows = [r for r in rows if r["m_pop"] is not None]
    sept_rows = [r for r in rows if r["s_pop"] is not None]
    common_rows = [r for r in rows if r["m_pop"] is not None and r["s_pop"] is not None]
    added_sept = [r for r in rows if r["m_pop"] is None and r["s_pop"] is not None]
    pop_changed = [r["iso"] for r in common_rows if r["m_pop"] != r["s_pop"]]
    all_hcs = [r["m_hc"] for r in march_rows] + [r["s_hc"] for r in sept_rows]
    grid_5e5 = all((hc % Decimal("0.00005")) == 0 for hc in all_hcs)
    print("======================================================================")
    print("[1] EMBEDDED TRANSCRIPT INTEGRITY & COVERAGE AUDIT")
    print("======================================================================")
    print(f"Transcript UTF-8 bytes : {actual_len} (expected {EXPECTED_DATA_BYTES})")
    print(f"Transcript SHA256      : {actual_sha}")
    print(f"SHA256 verification    : PASS")
    print(f"Deduplicated economies : {len(rows)} total | March={len(march_rows)} (raw CSV=219 incl. 2 CHN subnational)")
    print(f"                         September={len(sept_rows)} (raw CSV=220 incl. 2 CHN subnational)")
    print(f"Common economies       : {len(common_rows)} | Sept-only additions: {[r['iso'] for r in added_sept]}")
    print(f"Common pop changes     : {len(pop_changed)} economies changed population between M and S")
    print(f"Country rate grid      : All {len(all_hcs)} country headcounts exact multiples of 0.00005 = {grid_5e5}")
    print("======================================================================")
    print("[2] DISPLAY ROUNDING vs UNROUNDED GLOBAL HEADCOUNT AUDIT")
    print("======================================================================")
    print(f"March 2026 WLD rate    : {wld_m_hc} ({wld_m_hc*100:.6f}%, 1-dec display: 10.0%, already < 10%)")
    print(f"Sept  2026 WLD rate    : {wld_s_hc} ({wld_s_hc*100:.6f}%, 1-dec display: 9.8%)")
    print(f"Unrounded rate drop    : {(wld_m_hc - wld_s_hc)*100:.6f} percentage points (naive display diff: 0.200000 pp)")
    wld_net_down_int = wld_m_pip - wld_s_pip
    wld_m_prod = wld_m_pop * wld_m_hc
    wld_s_prod = wld_s_pop * wld_s_hc
    wld_net_down_prod = wld_m_prod - wld_s_prod
    ind = next(r for r in common_rows if r["iso"] == "IND")
    ind_down = ind["down_rev"]
    sum_abs_common = sum(abs(r["down_rev"]) for r in common_rows)
    ratio1 = ind_down / wld_net_down_int
    ratio2 = ind_down / sum_abs_common
    cond0 = wld_net_down_int > 0
    cond1 = ratio1 >= Decimal("0.90")
    cond2 = ratio2 < Decimal("0.50")
    print("======================================================================")
    print("[3] PRE-FROZEN PRIMARY HYPOTHESIS TEST (YEAR=2026, $3.00/DAY, 2021 PPP)")
    print("======================================================================")
    print(f"WLD March pop_in_poverty (int) : {int(wld_m_pip):,d}")
    print(f"WLD Sept  pop_in_poverty (int) : {int(wld_s_pip):,d}")
    print(f"Official WLD net downward (D1) : {int(wld_net_down_int):,d} people")
    print(f"IND March poor (pop * rate)    : {ind['m_poor']:,.4f} (pop={int(ind['m_pop']):,d}, rate={ind['m_hc']})")
    print(f"IND Sept  poor (pop * rate)    : {ind['s_poor']:,.4f} (pop={int(ind['s_pop']):,d}, rate={ind['s_hc']})")
    print(f"IND downward revision (Num)    : {ind_down:,.4f} people")
    print(f"Common 217 gross |rev| sum(D2) : {sum_abs_common:,.5f} people")
    print(f"Ratio 1 (IND / Official Net)   : {ratio1:.12f} ({ratio1*100:.6f}%) [Threshold >= 90.0%] -> {'PASS' if cond1 else 'FAIL'}")
    print(f"Ratio 2 (IND / Common Gross)   : {ratio2:.12f} ({ratio2*100:.6f}%) [Threshold <  50.0%] -> {'PASS' if cond2 else 'FAIL'}")
    print(f"Condition 0 (Global net down)  : {cond0}")
    verdict = "SUPPORTED" if (cond0 and cond1 and cond2) else "REFUTED (NEGATIVE RESULT)"
    print(f"PRE-FROZEN CONJUNCTIVE VERDICT : {verdict}")
    sum_m_pop = sum(r["m_pop"] for r in march_rows)
    sum_s_pop = sum(r["s_pop"] for r in sept_rows)
    sum_m_poor = sum(r["m_poor"] for r in march_rows)
    sum_s_poor = sum(r["s_poor"] for r in sept_rows)
    grl = added_sept[0]
    up_rows = [r for r in common_rows if r["chg_sm"] > 0]
    dn_rows = [r for r in common_rows if r["down_rev"] > 0]
    dn_ex_ind = [r for r in dn_rows if r["iso"] != "IND"]
    zero_rows = [r for r in common_rows if r["down_rev"] == 0]
    zero_both0 = [r for r in zero_rows if r["m_hc"] == 0 and r["s_hc"] == 0]
    up_sum = sum(r["chg_sm"] for r in up_rows)
    dn_sum = sum(r["down_rev"] for r in dn_rows)
    dn_ex_ind_sum = sum(r["down_rev"] for r in dn_ex_ind)
    non_ind_gross = up_sum + dn_ex_ind_sum
    non_ind_net_chg = up_sum - dn_ex_ind_sum
    common_net_down = dn_sum - up_sum
    all_sum_net_down = sum_m_poor - sum_s_poor
    print("======================================================================")
    print("[4] GLOBAL RECONCILIATION & CROSS-COUNTRY OFFSETTING LEDGER")
    print("======================================================================")
    print(f"March pop sum vs WLD_M_pop     : {int(sum_m_pop):,d} vs {int(wld_m_pop):,d} (residual = {int(sum_m_pop - wld_m_pop)})")
    print(f"Sept  pop sum vs WLD_S_pop     : {int(sum_s_pop):,d} vs {int(wld_s_pop):,d} (residual = {int(sum_s_pop - wld_s_pop)})")
    print(f"Pop coverage change (S - M)    : +{int(sum_s_pop - sum_m_pop):,d} (GRL = +{int(grl['s_pop']):,d})")
    print(f"March poor sum vs WLD_M_pip    : {sum_m_poor:,.5f} vs {int(wld_m_pip):,d} (int rounding diff = {sum_m_poor - wld_m_pip:+.5f})")
    print(f"March poor sum vs WLD_M_prod   : diff = {sum_m_poor - wld_m_prod:+.12f} people")
    print(f"Sept  poor sum vs WLD_S_pip    : {sum_s_poor:,.5f} vs {int(wld_s_pip):,d} (int rounding diff = {sum_s_poor - wld_s_pip:+.5f})")
    print(f"Sept  poor sum vs WLD_S_prod   : diff = {sum_s_poor - wld_s_prod:+.12f} people")
    print(f"Common 217 net downward (M-S)  : {common_net_down:,.5f}")
    print(f"  + IND downward (1 econ)      : +{ind_down:,.5f}")
    print(f"  + Other downward ({len(dn_ex_ind)} econs) : +{dn_ex_ind_sum:,.5f}")
    print(f"  - Upward revised ({len(up_rows)} econs) : -{up_sum:,.5f} (S-M = +{up_sum:,.5f})")
    print(f"  + Unchanged ({len(zero_rows)} econs)     : 0.00000 ({len(zero_both0)} at zero, {len(zero_rows)-len(zero_both0)} positive unchanged)")
    print(f"Non-IND 216 net change (S-M)   : {non_ind_net_chg:+,.5f} (net downward M-S = {-non_ind_net_chg:+,.5f})")
    print(f"Non-IND 216 gross |rev| sum    : {non_ind_gross:,.5f} ({(non_ind_gross/sum_abs_common)*100:.6f}% of common gross)")
    print(f"Non-IND upward/downward offset : {(up_sum/dn_ex_ind_sum)*100:.6f}% of non-IND downward cancelled by upward")
    print(f"Less Sept added GRL poor       : -{grl['s_poor']:.5f}")
    print(f"Equals all-economy sum (M-S)   : {all_sum_net_down:,.5f}")
    print(f"Less integer rounding shift    : {wld_net_down_int - all_sum_net_down:+.5f}")
    print(f"Equals Official WLD int (M-S)  : {int(wld_net_down_int):,d}")
    print("======================================================================")
    print("[5] LARGEST OPPOSITE-DIRECTION (UPWARD) & SAME-DIRECTION (DOWNWARD) REVISIONS")
    print("======================================================================")
    print("Top 15 Upward Revisions (S - M > 0, opposite to India):")
    for idx, r in enumerate(sorted(up_rows, key=lambda x: x["chg_sm"], reverse=True)[:15], 1):
        print(f"  {idx:2d}. {r['iso']} | pop={int(r['m_pop']):11,d} | M={r['m_hc']:.5f} -> S={r['s_hc']:.5f} | S-M = +{r['chg_sm']:12,.4f}")
    print("Top 15 Downward Revisions (M - S > 0, including India):")
    for idx, r in enumerate(sorted(dn_rows, key=lambda x: x["down_rev"], reverse=True)[:15], 1):
        print(f"  {idx:2d}. {r['iso']} | pop={int(r['m_pop']):11,d} | M={r['m_hc']:.5f} -> S={r['s_hc']:.5f} | S-M = -{r['down_rev']:12,.4f}")
    print("======================================================================")
    print("[6] SENSITIVITY MATRIX & COUNTEREXAMPLE THRESHOLD")
    print("======================================================================")
    ind_u_sept = ind["s_pop"] * (ind["m_hc"] - ind["s_hc"])
    gross_u_sept = sum(r["s_pop"] * abs(r["m_hc"] - r["s_hc"]) for r in common_rows)
    wld_rate_eff_sept_pop = wld_s_pop * (wld_m_hc - wld_s_hc)
    wld_rate_eff_mar_pop = wld_m_pop * (wld_m_hc - wld_s_hc)
    gross_all_218 = sum_abs_common + grl["s_poor"]
    ind_int_diff = round_int(ind["m_poor"]) - round_int(ind["s_poor"])
    gross_int_common = sum(abs(round_int(r["m_poor"]) - round_int(r["s_poor"])) for r in common_rows)
    print(f"S1 Baseline (version pop, WLD int net, common gross) : R1={ratio1*100:.6f}% | R2={ratio2*100:.6f}%")
    print(f"S2a Unified Sept pop across common (P_S == P_M)      : R1={(ind_u_sept/wld_net_down_int)*100:.6f}% | R2={(ind_u_sept/gross_u_sept)*100:.6f}%")
    print(f"S2b Unified Sept WLD pop * WLD rate drop denominator : R1={(ind_u_sept/wld_rate_eff_sept_pop)*100:.6f}% (denom={wld_rate_eff_sept_pop:,.4f})")
    print(f"S2c Unified Mar  WLD pop * WLD rate drop denominator : R1={(ind_down/wld_rate_eff_mar_pop)*100:.6f}% (denom={wld_rate_eff_mar_pop:,.4f})")
    print(f"S3a Common-217 net denom (excl GRL +39.6347 poor)    : R1={(ind_down/common_net_down)*100:.6f}% | R2={ratio2*100:.6f}%")
    print(f"S3b All-218 gross denom (incl GRL |0-39.6347|)       : R1={ratio1*100:.6f}% | R2={(ind_down/gross_all_218)*100:.6f}%")
    print(f"S4  WLD unrounded pop*hc diff net denominator        : R1={(ind_down/wld_net_down_prod)*100:.6f}% (denom={wld_net_down_prod:,.5f})")
    print(f"S5  All-218 country unrounded sum net denominator    : R1={(ind_down/all_sum_net_down)*100:.6f}% (denom={all_sum_net_down:,.5f})")
    print(f"S6  Country-level integer-rounded poor before diff   : R1={(Decimal(ind_int_diff)/wld_net_down_int)*100:.6f}% | R2={(Decimal(ind_int_diff)/Decimal(gross_int_common))*100:.6f}%")
    shortfall_for_50 = ind_down - non_ind_gross
    print(f"Counterexample threshold for R2 < 50% : Non-IND gross |rev| must exceed {ind_down:,.4f}")
    print(f"Actual Non-IND gross |rev| : {non_ind_gross:,.5f} (shortfall = {shortfall_for_50:,.5f}, factor = {ind_down/non_ind_gross:.6f}x)")
    print("======================================================================")
    print("[7] CONSERVATIVE INDEPENDENT RATE-PERTURBATION BOUNDS (NOT OFFICIAL CIs)")
    print("======================================================================")
    for d_str in ("0.000005", "0.00005"):
        for clamp_flag in (True, False):
            b = compute_perturbation_bounds(common_rows, wld_m, wld_s, d_str, clamp_flag)
            tag = "clamped [0,1]" if clamp_flag else "unclamped +-d"
            print(f"delta = +-{d_str} ({tag}):")
            print(f"  Ratio 1 (fixed WLD int)    : [{b['r1_min']*100:.6f}%, {b['r1_max']*100:.6f}%] (min >= 90%: {b['r1_min'] >= Decimal('0.9')})")
            print(f"  Ratio 1 (WLD hc also +-d)  : [{b['r1_wfloat_min']*100:.6f}%, {b['r1_wfloat_max']*100:.6f}%] (min >= 90%: {b['r1_wfloat_min'] >= Decimal('0.9')})")
            print(f"  Ratio 2 (exact coupled)    : [{b['r2_min']*100:.6f}%, {b['r2_max']*100:.6f}%] (min <  50%: {b['r2_min'] < Decimal('0.5')})")
    print("======================================================================")
    print("[8] COMPLETE 218-ECONOMY TWO-VINTAGE COMPARISON TABLE")
    print("======================================================================")
    print("ISO3 | M_Pop | M_Rate | M_Poor | S_Pop | S_Rate | S_Poor | Chg(S-M) | Abs_Rev | Net_Shr(%) | Gross_Shr(%)")
    for r in rows:
        mp_s = "-" if r["m_pop"] is None else str(int(r["m_pop"]))
        mh_s = "-" if r["m_hc"] is None else f"{r['m_hc']:.5f}"
        mpr_s = "-" if r["m_poor"] is None else f"{r['m_poor']:.4f}"
        sp_s = "-" if r["s_pop"] is None else str(int(r["s_pop"]))
        sh_s = "-" if r["s_hc"] is None else f"{r['s_hc']:.5f}"
        spr_s = "-" if r["s_poor"] is None else f"{r['s_poor']:.4f}"
        if r["chg_sm"] is None:
            chg_s = "NEW_SEPT(+39.6347)"
            abs_s = "EXCL_COMMON"
            nsh_s = "N/A"
            gsh_s = "N/A"
        else:
            chg_s = f"{r['chg_sm']:+.4f}"
            abs_v = abs(r["down_rev"])
            abs_s = f"{abs_v:.4f}"
            nsh_s = f"{(r['down_rev']/wld_net_down_int)*100:+.6f}"
            gsh_s = f"{(abs_v/sum_abs_common)*100:.6f}"
        print(f"{r['iso']} | {mp_s} | {mh_s} | {mpr_s} | {sp_s} | {sh_s} | {spr_s} | {chg_s} | {abs_s} | {nsh_s} | {gsh_s}")
# ----------------------------------------------------------------------
if __name__ == "__main__":
    main()
