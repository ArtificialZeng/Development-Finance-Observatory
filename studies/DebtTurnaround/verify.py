import hashlib
import itertools
from decimal import Decimal

DATA_SHA256 = "cc153a7f4bda3709e32de485efd39f69700dd6a1c5f321252acf0cfc14fdda2f"
FIG17_2024_USD = Decimal("-118400000000")
FIG17_2025_USD = Decimal("45400000000")

RAW_TRANSCRIPTION = """AFG -13220000 -35055000 -21340000 -13220000 -35055000 -21340000
AGO -7753547000 -4269912000 2748087000 -6595651811.6 -4474222039.4 1869985258.5
ALB 785567000 -176941000 247925000 463434586.2 -164408059.6 69360047.3
ARG -370274000 -4996367000 19018215000 1870426422.9 -2582250623.6 8122900288.6
ARM -438504000 -84594000 250042000 -325417624.1 -28492853.9 108194995.5
AZE -1391364000 -2964183000 -1748741000 -1395427896.3 -3230462237.4 -1278090094.3
BDI 20423000 862000 -21188000 20422929.2 862231.4 -21187900.2
BEN 1633455000 1319842000 877627000 1132877077.4 1286715906.3 905634715.4
BFA 2689000 -163205000 -162762000 216035518.8 394719435.8 372613578.9
BGD 6562957000 3752400000 2361148000 5445306479.3 4156372263.3 2298104557.3
BIH -186063000 161513000 783101000 -274194262.1 3696836.9 218842671.1
BLR -4608942000 -3468741000 -2037530000 -2512881942.9 -2301292365 -2303341424.5
BLZ -12803000 -18145000 -24255000 -279911.4 -17934054 -30111185.9
BOL -526659000 -1096229000 -165270000 -364193037 -854242028.7 -100554456.9
BRA -16796366000 -14098889000 520735000 -12858827766.2 -4327375579.6 -9714905873.1
BTN 54522000 164437000 -42005000 56718821 188761414.3 -57729396.1
BWA -66306000 186797000 65069000 -62103680.3 186797132.2 65069301.4
CAF 7131000 -12989000 1123000 7131122 -12989331.9 1122765.2
CHN -156021143000 -68097128000 -153678678000 -74352661015.6 5520507329 -66081318205.7
CIV 922409000 1581564000 334086000 1089734779.2 1740698014.7 455070563.5
CMR -490758000 367409000 257114000 -343281521.5 477319701.7 222425841.9
COD 768664000 398019000 1110043000 768664277 398018610.5 1110043042
COG -763276000 -670832000 710427000 -762834854.4 -668475822.4 712927524.7
COL 4889524000 -7434664000 18792653000 1765917512.2 -8450862865.8 14241639086.6
COM 15423000 9155000 22587000 15422535.2 9154891.5 22586957.2
CPV -46827000 -38441000 -37166000 -46827281.3 -38441084.1 -37165630
DJI 231081000 -31180000 -32607000 252445525.3 -30742276.9 -34659163.5
DMA 14809000 -29182000 94241000 16389707.3 -28746871.2 94698016
DOM 755273000 -2209936000 856171000 542195098.1 -579399492.8 2265771110.4
DZA -52149000 -125467000 -85217000 -114698521.5 -103546785.2 -100036585.7
ECU 731074000 -840103000 -2023156000 -691094943 -221421219.7 -1070604129.1
EGY 2269496000 -8007148000 28384000 1394907001.6 -8923906652.6 258870850.1
ERI -9389000 -18026000 -13884000 -9389161 -18026411.1 -13884220.8
ETH 2410181000 1253590000 1066547000 2410180719.8 1253590240.3 1066546919.1
FJI -1998000 209662000 -365371000 -68912429.9 49232532.6 -139974857.3
GAB -680776000 -647511000 436237000 -680776013.5 -647511058.9 436236955.4
GEO -222082000 -98275000 -98681000 133359989.1 -259818962.5 -247284126
GHA -1790314000 -419760000 39538000 481346426.9 495001790.9 -544270081.8
GIN 163888000 61702000 823746000 183363180.6 81342395.5 842222323
GMB 74960000 313373000 -42584000 74960155.3 29122927.1 -11083780
GNB -3564000 12268000 -19214000 -3563682.7 12267940.4 -19214483.9
GNQ -153363000 -139050000 -116587000 -153362597.1 -139050098.8 -116586506.8
GRD 22628000 7194000 -2324000 22628393.6 7194369.4 -2324307.9
GTM -794400000 22218000 2963084000 759484003.3 403202935.4 691152131
GUY 789096000 620885000 357578000 171969745.9 447141094.6 545458880.8
HND -681948000 752686000 -329406000 -550548272.3 428985528.8 -494246855.2
HTI -39335000 -510862000 -17649000 -41002000 -512090000 -18416000
IDN -5154615000 -5265907000 -101390000 3257676871 1496211655.1 2661303126.2
IND 12329081000 39116845000 8207292000 4981512483.5 20768254343.8 5346530994.4
IRN -34087000 -58335000 -51196000 -34087010.7 -58335219.5 -51195976.4
IRQ -2444845000 -1483725000 -1565775000 -2444845246.5 -1764225325.9 -1526775352.2
JAM -1679955000 -1251020000 -721273000 -976597178.2 -1060299983.2 -407736187
JOR 2158907000 -627515000 175983000 2424003177.3 385576953 673648586.8
KAZ -8210741000 -11547074000 10739868000 -4869873705.2 168962012.5 4740599307.9
KEN -464142000 -968446000 695309000 -283317453.2 -841504824.2 800744813.9
KGZ -47104000 894462000 562506000 99400363.1 33324280.9 743376163.8
KHM -117366000 -1594572000 -1692832000 979492991.1 1011871799.9 436010913.7
LAO -176359000 -758271000 -259641000 -369444471.6 -505462792.8 -409188192.6
LBN -3441899000 -1780717000 -1033976000 88649004.2 -43286352.7 -123735604.8
LBR 192006000 159534000 64665000 157621768.4 167547737.1 86940128.7
LCA 84156000 55247000 -8123000 84155565.8 55246726.2 -8123345.4
LKA 1865832000 -1605373000 -2381155000 2578986722.2 -1122566374 -2547042607
LMY -170467481000 -102966533000 48225469000 -42708958295.9 22047379899 52756793438.9
LSO -33719000 42391000 121918000 14860618.4 30779898 14092341.5
MAR 1780347000 -414788000 4931199000 1617915049.7 774251294.8 3502700694.5
MDA 143222000 211560000 951265000 253917908.7 345067319.8 361352555.5
MDG 448766000 400912000 420396000 462500630.6 414126723.6 464065921.7
MDV 167199000 516886000 -284254000 172524849.1 588632198 -228499397.3
MEX -16644105000 -19452223000 20012868000 -428119773.8 -18172525192.8 10432952886.4
MKD 315960000 334875000 20990000 238955572.4 213065958.5 -438759883.9
MLI 145093000 264007000 170464000 145092982.2 264007437.6 170464279.8
MMR -295107000 -348471000 -389937000 -358865807.9 -365708563.1 -323393052.9
MNE -589362000 -117312000 1187566000 -203014839.2 582715501.6 598769628.2
MNG 394214000 735061000 405893000 -314136949.7 -77874879.5 467023584.6
MOZ -1168114000 -876747000 1395992000 -82205940.8 -502636681 -182014494.3
MRT -123664000 -139472000 -78088000 -123663632.5 -139471859.1 -78088215.4
MUS 30098000 -745453000 444574000 203847081.7 -316268512.6 -397187691.3
MWI 287293000 166754000 192546000 287293127.5 166753871 192545509.7
NER 44438000 -164897000 501126000 44437954.7 -164897000.2 501125822.6
NGA 385911000 4331791000 -2006316000 2058095397.4 4648287124.7 2886821095.6
NIC 850000 -299566000 -131523000 132245574.5 -106052572 -125551006.5
NPL 494981000 571802000 776680000 563519989.5 413703721.5 511791189.1
PAK -826495000 -5635260000 -3558714000 -1127305133.4 -5804403023.5 -1775161947.6
PER -4403079000 -362814000 -3146077000 -2403785853.9 697568892.5 -996425214
PHL 9886532000 4966212000 5191313000 8291464871 5713592637.8 4979983063
PNG -2049382000 -3351417000 -2092910000 183916444.4 110902365.4 -185901386.7
PRY -28491000 1388835000 489300000 335513350.8 500335471.6 -234545976.4
RWA 1167059000 1367337000 883423000 942510480.6 1203257236.3 447351796.3
SDN -79116000 -74670000 -67608000 -79116181 -74669709.6 -67608348.4
SEN 6719603000 -1996441000 -546398000 3861866050.3 2949926302.4 -1356499276.2
SLB 71937000 93113000 95413000 42046585.6 91367634.7 85006629.2
SLE -2349000 -41097000 -42392000 -2349168 -41096519.8 -42391900.5
SLV -729677000 1316892000 675661000 -298683194.3 629421492.2 499341132.3
SOM -16017000 -5350000 -8158000 -16017206.1 -5350290.9 -8157982.1
SRB 4047005000 2680696000 1459571000 3000851542.7 2228416136.5 874392096.9
STP 22974000 13540000 12666000 22974281.5 13540403.4 12666292.1
SUR 625376000 499082000 2318114000 464818186.8 70354087.3 753742912.1
SWZ -98407000 92425000 175948000 -20073229.4 52957238.7 238813015.7
SYR -700000 -702000 -16218000 -700375.8 -702282.9 -16217590.2
TCD -117620000 234887000 -13925000 -117619763.2 234887117 -13925267.5
TGO 108744000 695283000 545577000 160743808.5 367532844.8 518349772.1
THA -9251840000 -5457685000 12943986000 -4851465149.8 -2935385154 2268020073.9
TJK -53562000 -155510000 -513383000 -69886194.9 -130362905.7 -311448360.6
TKM -832541000 -767626000 -673577000 -821437295.8 -759339398.6 -668233696.2
TLS 1769000 -5261000 8770000 1769340.3 -5261255.9 8770474.6
TON -14836000 -41735000 -18962000 -14835857.4 -41735368.4 -18962078.2
TUN -1166315000 -1246757000 -2409895000 -513072990.8 -881657915.6 -2131431506.4
TUR 321993000 -2474467000 48512650000 294962503.1 3439214211.8 14390483565.5
TZA 3088296000 898603000 2070713000 2238902422.7 1760483998.8 1565717470.6
UGA -620768000 -240020000 1495001000 977604400.4 -117082890.2 1888042949.1
UKR 25521691000 21479580000 38890969000 25772327942.9 22680245133.9 38043682950.5
UZB 5150548000 7789468000 11509035000 2606103026 5267472433.6 5114365863.6
VCT 58333000 103000000 109990000 58333225.2 102999549.3 109989808.9
VNM -5329293000 -13065271000 -8896235000 -3002784903.4 -4786008381.6 -4092865709.1
VUT -6789000 1621000 13839000 -6788837.2 1620503.5 13838650.7
WSM -34668000 -33032000 -27122000 -34082779.7 -33612345.3 -30645806
XKX 275676000 149466000 574220000 17853128 63902353.3 -11391993.7
YEM -88639000 -83771000 -85559000 -88639000 -83771336.2 -85558542.6
ZAF -10788980000 759180000 9268593000 -6126198282 2954035796.9 10771869988.3
ZMB -188901000 -1176338000 -1098370000 -13943542.6 -9659140.6 -284392745.2
ZWE 129494000 545352000 -399716000 364529342.7 863372898.2 -235128511.9
"""


def exact_median(values):
    ordered = sorted(values)
    count = len(ordered)
    mid = count // 2
    if count % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / Decimal(2)


def parse_records(raw_text):
    raw_bytes = raw_text.encode("utf-8")
    digest = hashlib.sha256(raw_bytes).hexdigest()
    if digest != DATA_SHA256:
        raise ValueError(f"SHA256 mismatch: {digest} != {DATA_SHA256}")
    economies = []
    lmy_row = None
    two = Decimal(2)
    for line in raw_text.splitlines():
        tokens = line.split(" ")
        if len(tokens) != 7 or "NA" in tokens:
            raise ValueError(f"Invalid or missing token in line: {line}")
        iso = tokens[0]
        d23, d24, d25, p23, p24, p25 = (Decimal(val) for val in tokens[1:])
        r23 = d23 - p23
        r24 = d24 - p24
        r25 = d25 - p25
        record = {
            "iso": iso,
            "d23": d23,
            "d24": d24,
            "d25": d25,
            "p23": p23,
            "p24": p24,
            "p25": p25,
            "r23": r23,
            "r24": r24,
            "r25": r25,
            "inc_a": d25 - d24,
            "inc_b": d25 - (d23 + d24) / two,
            "p_inc_a": p25 - p24,
            "p_inc_b": p25 - (p23 + p24) / two,
            "r_inc_a": r25 - r24,
            "r_inc_b": r25 - (r23 + r24) / two,
        }
        if iso == "LMY":
            lmy_row = record
        else:
            economies.append(record)
    return len(raw_bytes), digest, economies, lmy_row


def main():
    byte_len, digest, economies, lmy = parse_records(RAW_TRANSCRIPTION)
    print(f"INPUT_BYTES={byte_len}")
    print(f"INPUT_SHA256={digest}")
    print(f"ECONOMY_COUNT={len(economies)}")

    t23 = sum(e["d23"] for e in economies)
    t24 = sum(e["d24"] for e in economies)
    t25 = sum(e["d25"] for e in economies)
    p23 = sum(e["p23"] for e in economies)
    p24 = sum(e["p24"] for e in economies)
    p25 = sum(e["p25"] for e in economies)
    r23 = sum(e["r23"] for e in economies)
    r24 = sum(e["r24"] for e in economies)
    r25 = sum(e["r25"] for e in economies)

    print("--- RECONCILIATION ---")
    print(f"SUM120_DLXF: 2023={t23} 2024={t24} 2025={t25}")
    print(f"LMY_DLXF: 2023={lmy['d23']} 2024={lmy['d24']} 2025={lmy['d25']}")
    print(f"DIFF_DLXF_SUM120_MINUS_LMY: 2023={t23 - lmy['d23']} 2024={t24 - lmy['d24']} 2025={t25 - lmy['d25']}")
    print(f"SUM120_DPPG: 2023={p23} 2024={p24} 2025={p25}")
    print(f"LMY_DPPG: 2023={lmy['p23']} 2024={lmy['p24']} 2025={lmy['p25']}")
    print(f"DIFF_DPPG_SUM120_MINUS_LMY: 2023={p23 - lmy['p23']} 2024={p24 - lmy['p24']} 2025={p25 - lmy['p25']}")
    guy = next(e for e in economies if e["iso"] == "GUY")
    guy_exact = (
        t23 - lmy["d23"] == guy["d23"]
        and t24 - lmy["d24"] == guy["d24"]
        and t25 - lmy["d25"] == guy["d25"]
        and p23 - lmy["p23"] == guy["p23"]
        and p24 - lmy["p24"] == guy["p24"]
        and p25 - lmy["p25"] == guy["p25"]
    )
    print(f"GUYANA_EXACT_RECONCILIATION={guy_exact}")
    print(f"LMY_DPNG: 2024={lmy['r24']} 2025={lmy['r25']}")
    print(f"FIG17_HEADLINE: 2024={FIG17_2024_USD} 2025={FIG17_2025_USD}")
    print(f"PRECONDITION_2024_NEG_2025_POS={t24 < 0 and t25 > 0}")

    print("--- EXHAUSTIVE SEARCH k=1 AND k=2 ---")
    k1_sets = []
    k1_ranked = []
    for e in economies:
        ba = t25 - e["inc_a"]
        bb = t25 - e["inc_b"]
        worst = max(ba, bb)
        k1_ranked.append((worst, e["iso"], ba, bb))
        if ba <= 0 and bb <= 0:
            k1_sets.append((e["iso"], ba, bb, worst))
    k1_ranked.sort()
    print(f"K1_FEASIBLE_COUNT={len(k1_sets)}")
    for iso, ba, bb, worst in k1_sets:
        print(f"K1_MINIMAL: {iso} bal_a={ba} bal_b={bb} max_bal={worst}")
    w2, iso2, ba2, bb2 = k1_ranked[1]
    print(f"K1_SECOND_BEST: {iso2} bal_a={ba2} bal_b={bb2} max_bal={w2}")

    k1_isos = {item[0] for item in k1_sets}
    k2_feasible = []
    k2_inclusion_minimal = []
    k2_single_baseline_non_k1 = []
    k2_tur_failures = []
    for e1, e2 in itertools.combinations(economies, 2):
        ba = t25 - (e1["inc_a"] + e2["inc_a"])
        bb = t25 - (e1["inc_b"] + e2["inc_b"])
        worst = max(ba, bb)
        if ba <= 0 and bb <= 0:
            entry = (e1["iso"], e2["iso"], ba, bb, worst)
            k2_feasible.append(entry)
            if e1["iso"] not in k1_isos and e2["iso"] not in k1_isos:
                k2_inclusion_minimal.append(entry)
        else:
            if "TUR" in (e1["iso"], e2["iso"]):
                k2_tur_failures.append((e1["iso"], e2["iso"], ba, bb, worst))
            elif (ba <= 0) != (bb <= 0):
                k2_single_baseline_non_k1.append((e1["iso"], e2["iso"], ba, bb, worst))

    k2_feasible.sort(key=lambda item: item[4])
    k2_inclusion_minimal.sort(key=lambda item: item[4])
    k2_tur_failures.sort(key=lambda item: item[4], reverse=True)
    print(f"K2_TOTAL_TESTED={len(economies) * (len(economies) - 1) // 2}")
    print(f"K2_FEASIBLE_COUNT={len(k2_feasible)}")
    best_k2 = k2_feasible[0]
    print(f"K2_MINIMAX_STRONGEST: {best_k2[0]},{best_k2[1]} bal_a={best_k2[2]} bal_b={best_k2[3]} max_bal={best_k2[4]}")
    print(f"K2_INCLUSION_MINIMAL_NON_TUR_COUNT={len(k2_inclusion_minimal)}")
    for iso_a, iso_b, ba, bb, worst in k2_inclusion_minimal:
        print(f"K2_INCLUSION_MINIMAL: {iso_a},{iso_b} bal_a={ba} bal_b={bb} max_bal={worst}")
    for iso_a, iso_b, ba, bb, worst in k2_single_baseline_non_k1:
        print(f"K2_ONE_BASELINE_COUNTEREXAMPLE: {iso_a},{iso_b} bal_a={ba} bal_b={bb}")
    print(f"K2_TUR_PAIR_FAILURES_COUNT={len(k2_tur_failures)}")
    for iso_a, iso_b, ba, bb, worst in k2_tur_failures:
        print(f"K2_TUR_FAILURE: {iso_a},{iso_b} bal_a={ba} bal_b={bb}")

    print("--- PPG VS PNG DECOMPOSITION ---")
    print(f"PANEL120_INC_A: total={t25 - t24} dppg={p25 - p24} dpng={r25 - r24}")
    print(f"PANEL120_INC_B: total={t25 - (t23 + t24) / Decimal(2)} dppg={p25 - (p23 + p24) / Decimal(2)} dpng={r25 - (r23 + r24) / Decimal(2)}")
    for code in ("TUR", "MEX", "ARG", "COL", "KAZ", "THA", "UKR", "BRA", "CHN", "IND"):
        e = next(rec for rec in economies if rec["iso"] == code)
        print(f"DECOMP_{code}: d25={e['d25']} inc_a={e['inc_a']} p_inc_a={e['p_inc_a']} r_inc_a={e['r_inc_a']} inc_b={e['inc_b']} p_inc_b={e['p_inc_b']} r_inc_b={e['r_inc_b']}")

    print("--- BREADTH AND EX-CHINA ---")
    for label, panel in (("ALL120", economies), ("EX_CHN119", [e for e in economies if e["iso"] != "CHN"])):
        n = len(panel)
        s23 = sum(e["d23"] for e in panel)
        s24 = sum(e["d24"] for e in panel)
        s25 = sum(e["d25"] for e in panel)
        pos23 = sum(1 for e in panel if e["d23"] > 0)
        pos24 = sum(1 for e in panel if e["d24"] > 0)
        pos25 = sum(1 for e in panel if e["d25"] > 0)
        imp_a = sum(1 for e in panel if e["inc_a"] > 0)
        imp_b = sum(1 for e in panel if e["inc_b"] > 0)
        flip_a = sum(1 for e in panel if e["d24"] < 0 and e["d25"] > 0)
        flip_b = sum(1 for e in panel if (e["d23"] + e["d24"]) / Decimal(2) < 0 and e["d25"] > 0)
        med23 = exact_median([e["d23"] for e in panel])
        med24 = exact_median([e["d24"] for e in panel])
        med25 = exact_median([e["d25"] for e in panel])
        print(f"{label}: N={n} s23={s23} s24={s24} s25={s25} pos23={pos23} pos24={pos24} pos25={pos25} imp_a={imp_a} imp_b={imp_b} flip_a={flip_a} flip_b={flip_b} med23={med23} med24={med24} med25={med25}")

    ex_chn = [e for e in economies if e["iso"] != "CHN"]
    t25_ex = sum(e["d25"] for e in ex_chn)
    top_ex_b = sorted(ex_chn, key=lambda rec: rec["inc_b"], reverse=True)
    max8_b = sum(rec["inc_b"] for rec in top_ex_b[:8])
    top9_a = sum(rec["inc_a"] for rec in top_ex_b[:9])
    top9_b = sum(rec["inc_b"] for rec in top_ex_b[:9])
    print(f"EX_CHN_MAX8_INC_B={max8_b} EX_CHN_T25={t25_ex} K8_IMPOSSIBLE={max8_b < t25_ex}")
    print(f"EX_CHN_TOP9_ISOS={','.join(rec['iso'] for rec in top_ex_b[:9])}")
    print(f"EX_CHN_TOP9_BAL: bal_a={t25_ex - top9_a} bal_b={t25_ex - top9_b}")

    print("--- ECONOMY_BY_ECONOMY_INCREMENTS (ALL 120) ---")
    ranked_all = sorted(economies, key=lambda rec: min(rec["inc_a"], rec["inc_b"]), reverse=True)
    for rank, e in enumerate(ranked_all, 1):
        ba = t25 - e["inc_a"]
        bb = t25 - e["inc_b"]
        print(f"RANK_{rank:03d}_{e['iso']}: d25={e['d25']} inc_a={e['inc_a']} inc_b={e['inc_b']} p_inc_a={e['p_inc_a']} r_inc_a={e['r_inc_a']} bal_a={ba} bal_b={bb}")


if __name__ == "__main__":
    main()
