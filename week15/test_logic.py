import logic
from urllib.parse import quote

def run_tests():
    rows = logic.load_library()
    passed = 0
    total = 20

    # Test Cases
    tests = []

    # 1. len(load_library())
    tests.append((1, len(rows), 229))

    # 2. len(get_sido_list(rows))
    tests.append((2, len(logic.get_sido_list(rows)), 16))

    # 3. get_sido_list(rows)[0]
    tests.append((3, logic.get_sido_list(rows)[0], "강원특별자치도"))

    # 4. get_sigungu_list(rows, "제주특별자치도")
    tests.append((4, logic.get_sigungu_list(rows, "제주특별자치도"), ["서귀포시", "제주시"]))

    # 5. get_sigungu_list(rows, "없는도")
    tests.append((5, logic.get_sigungu_list(rows, "없는도"), []))

    # 6. gap_level(0, 66.7)
    tests.append((6, logic.gap_level(0, 66.7), "red"))

    # 7. gap_level(1, 50.0)
    tests.append((7, logic.gap_level(1, 50.0), "orange"))

    # 8. gap_level(1, 46.7)
    tests.append((8, logic.gap_level(1, 46.7), "green"))

    # 9. gap_level(4, 80.0)
    tests.append((9, logic.gap_level(4, 80.0), "green"))

    # 10. library_card(rows, "전남광주통합특별시", "완도군")
    card10, err10 = logic.library_card(rows, "전남광주통합특별시", "완도군")
    if err10 is None and card10 is not None:
        valid10 = (card10['total'] == 3 and card10['hub'] == 0 and card10['suspect'] == 3 and 
                   card10['weekend_closed'] == 2 and abs(card10['weekend_closed_pct'] - 66.7) < 0.1 and 
                   card10['level'] == "red" and card10['level_text'] == "거점 도서관 없음")
        tests.append((10, valid10, True))
    else:
        tests.append((10, (card10, err10), ({"total": 3, "hub": 0, "suspect": 3, "weekend_closed": 2, "weekend_closed_pct": 66.7, "level": "red", "level_text": "거점 도서관 없음"}, None)))

    # 11. library_card(rows, "경상남도", "하동군")
    card11, err11 = logic.library_card(rows, "경상남도", "하동군")
    if err11 is None and card11 is not None:
        valid11 = (card11['total'] == 12 and card11['hub'] == 1 and card11['small'] == 11 and 
                   abs(card11['weekend_closed_pct'] - 91.7) < 0.1 and card11['level'] == "orange" and 
                   card11['level_text'] == "거점 1곳 · 주말 휴관 많음")
        tests.append((11, valid11, True))
    else:
        tests.append((11, (card11, err11), ({"total": 12, "hub": 1, "small": 11, "weekend_closed_pct": 91.7, "level": "orange", "level_text": "거점 1곳 · 주말 휴관 많음"}, None)))

    # 12. library_card(rows, "강원특별자치도", "강릉시")
    card12, err12 = logic.library_card(rows, "강원특별자치도", "강릉시")
    if err12 is None and card12 is not None:
        valid12 = (card12['total'] == 11 and card12['hub'] == 4 and card12['level'] == "green" and card12['level_text'] == "균형")
        tests.append((12, valid12, True))
    else:
        tests.append((12, (card12, err12), ({"total": 11, "hub": 4, "level": "green", "level_text": "균형"}, None)))

    # 13. library_card(rows, "서울특별시", "중구")
    card13, err13 = logic.library_card(rows, "서울특별시", "중구")
    tests.append((13, card13['total'] if card13 else None, 19))

    # 14. library_card(rows, "부산광역시", "중구")
    card14, err14 = logic.library_card(rows, "부산광역시", "중구")
    tests.append((14, card14['total'] if card14 else None, 5))

    # 15. library_card(rows, "", "완도군")
    tests.append((15, logic.library_card(rows, "", "완도군"), (None, "시도를 선택해주세요")))

    # 16. library_card(rows, "경상남도", "  ")
    tests.append((16, logic.library_card(rows, "경상남도", "  "), (None, "시군구를 선택해주세요")))

    # 17. library_card(rows, None, None)
    tests.append((17, logic.library_card(rows, None, None), (None, "시도를 선택해주세요")))

    # 18. library_card(rows, "경상남도", "완도군")
    tests.append((18, logic.library_card(rows, "경상남도", "완도군"), (None, "등록된 도서관 정보가 없습니다")))

    # 19. library_card(rows, " 경상남도 ", " 하동군 ")
    card19, err19 = logic.library_card(rows, " 경상남도 ", " 하동군 ")
    if err19 is None and card19 is not None:
        tests.append((19, card19['total'], 12))
    else:
        tests.append((19, (card19, err19), ({"total": 12}, None)))

    # 20. 10번을 부른 뒤 "level" in rows[0]
    # Since we don't want to modify original rows, we check if the first row of the *original* rows has 'level'
    # However, the test says: 10번을 부른 뒤 "level" in rows[0]
    # We should ensure our library_card doesn't mutate original rows.
    # Let's check the original rows.
    tests.append((20, "level" in rows[0], False))

    # 21. len(load_smoking())
    srows = logic.load_smoking()
    tests.append((21, len(srows), 17))

    # 22. load_smoking()[0]
    tests.append((22, srows[0], {"region": "대구광역시", "registered": 12023, "high_pct": 21.8, "camp_use": 325, "camp_per_1000": 124.0}))

    # 23. len(result)
    result = logic.smoking_priority(srows)
    tests.append((23, len(result), 17))

    tests.append((24, (result[0]["region"], result[0]["rank"], result[0]["camp_use"]), ("세종특별자치시", 1, 0)))
    tests.append((25, (result[1]["region"], result[1]["rank"], result[1]["camp_per_1000"]), ("경상남도", 2, 108.0)))
    tests.append((26, (result[2]["region"], result[2]["rank"]), ("서울특별시", 3)))
    tests.append((27, (result[16]["region"], result[16]["rank"], result[16]["camp_per_1000"]), ("울산광역시", 17, 511.0)))
    tests.append((28, ("rank" in srows[0], srows[0]["region"]), (False, "대구광역시")))

    scard, serr = logic.library_card(rows, "전남광주통합특별시", "완도군")
    hcard, herr = logic.library_card(rows, "경상남도", "하동군")
    sprompt = logic.build_summary_prompt(scard)
    tests.append((29, logic.fallback_summary(scard), "전남광주통합특별시 완도군에는 등록된 도서관이 3곳 있고, 그중 대형 거점은 0곳입니다. 주말에 쉬는 곳은 66.7%입니다."))
    tests.append((30, logic.fallback_summary(hcard), "경상남도 하동군에는 등록된 도서관이 12곳 있고, 그중 대형 거점은 1곳입니다. 주말에 쉬는 곳은 91.7%입니다."))
    tests.append((31, "완도군" in sprompt, True))
    tests.append((32, "아래 숫자만 사용" in sprompt, True))
    tests.append((33, "두 문장" in sprompt, True))
    tests.append((34, "66.7" in sprompt, True))
    tests.append((35, "거점 도서관 없음" in sprompt, True))
    tests.append((36, logic.is_safe_summary(logic.fallback_summary(scard), scard), True))
    tests.append((37, logic.is_safe_summary("", scard), False))
    tests.append((38, logic.is_safe_summary(None, scard), False))
    tests.append((39, logic.is_safe_summary("완도군에는 도서관이 5곳 있습니다.", scard), False))
    tests.append((40, logic.is_safe_summary("완도군은 거점 도서관이 없습니다.", scard), True))
    tests.append((41, logic.is_safe_summary(logic.fallback_summary(hcard), hcard), True))
    gap = logic.load_gap()
    sinan = [r for r in gap if r["sigungu"] == "신안군"][0]
    yeongjong = [r for r in gap if r["sigungu"] == "영종구"][0]
    tests.append((42, len(gap), 230))
    tests.append((43, len(logic.get_sido_list(gap)), 16))
    tests.append((44, logic.get_sigungu_list(gap, "세종특별자치시"), ["세종시"]))
    tests.append((45, (sinan["pop"], type(sinan["pop"]).__name__, sinan["map_x"], sinan["lacking_count"]), (42337, "int", 60, 5)))
    tests.append((46, (sinan["access_pct"], sinan["doctors_per_1k"], type(sinan["doctors_per_1k"]).__name__), (85.5, 0.661, "float")))
    tests.append((47, (sinan["level_access"], sinan["cluster_name"], sinan["library_region"]), ("부족", "의료가 멀고 공공임대가 적지만 아동돌봄 시설은 많은 유형", "전남광주통합특별시|신안군")))
    tests.append((48, (yeongjong["library_region"], yeongjong["new_gu"], yeongjong["access_source"]), ("", 1, "직선거리(2026)")))
    tests.append((49, logic.show_number(0), "0"))
    tests.append((50, logic.show_number(0.0), "0"))
    tests.append((51, logic.show_number(0.661), "0.66"))
    tests.append((52, logic.show_number(1.254), "1.3"))
    tests.append((53, logic.show_number(85.5), "85.5"))
    tests.append((54, logic.show_number(42.31), "42.3"))
    med = logic.gap_medians(gap)
    tests.append((55, len(logic.GAP_DOMAINS), 9))
    tests.append((56, [d["name"] for d in logic.GAP_DOMAINS], ["의료거리", "의료자원", "노인돌봄", "영유아보육", "아동돌봄", "장애인", "저소득", "주거", "도서관"]))
    tests.append((57, sum(len(d["items"]) for d in logic.GAP_DOMAINS), 18))
    tests.append((58, len(med), 18))
    tests.append((59, logic.show_number(med["doctors_per_1k"]), "1.3"))
    tests.append((60, logic.show_number(med["pharmacy_per_10k"]), "4.7"))
    tests.append((61, logic.show_number(med["senior_center_per_old_10k"]), "0.41"))
    tests.append((62, logic.show_number(med["lib_per_100k"]), "3.1"))
    tests.append((63, logic.gap_card(gap, "", ""), (None, "시도를 선택해주세요")))
    tests.append((64, logic.gap_card(gap, "인천광역시", ""), (None, "시군구를 선택해주세요")))
    tests.append((65, logic.gap_card(gap, "경상남도", "신안군"), (None, "등록된 지역 정보가 없습니다")))
    gcard, gmsg = logic.gap_card(gap, "전남광주통합특별시", "신안군")
    tests.append((66, (gmsg, gcard["pop"], gcard["lacking_count"], gcard["unsure_count"]), (None, 42337, 5, 1)))
    tests.append((67, [d["name"] for d in gcard["domains"]], ["의료거리", "의료자원", "노인돌봄", "영유아보육", "아동돌봄", "장애인", "저소득", "주거", "도서관"]))
    tests.append((68, [d["level"] for d in gcard["domains"]], ["부족", "경계", "부족", "부족", "비슷", "비슷", "부족", "부족", "부족"]))
    tests.append((69, gcard["lacking_names"], ["의료거리", "노인돌봄", "영유아보육", "저소득", "주거"]))
    tests.append((70, gcard["domains"][1]["items"][0], {"label": "주민 천 명당 의사 수", "value": "0.66", "unit": "명", "median": "1.3", "raw": 0.661, "tag": "보험·민간 포함", "worse": True}))
    tests.append((71, (gcard["domains"][0]["lines"], gcard["domains"][1]["lines"]), (["이 지역 안에는 분만 가능한 기관이 없습니다."], ["기준선에 가까운 보통입니다. 계산에 따라 판정이 달라질 수 있습니다."])))
    tests.append((72, (gcard["domains"][0]["basis"] == logic.BASIS_ACCESS, gcard["domains"][2]["basis"] == logic.BASIS_NATION), (True, True)))
    tests.append((73, (gcard["cluster_name"], gcard["cluster_unsure"], gcard["library_region"]), ("의료가 멀고 공공임대가 적지만 아동돌봄 시설은 많은 유형", 0, "전남광주통합특별시|신안군")))
    ycard, ymsg = logic.gap_card(gap, "인천광역시", "영종구")
    tests.append((74, (ycard["domains"][0]["level"], ycard["domains"][0]["basis"] == logic.BASIS_ACCESS_NEW), ("경계", True)))
    tests.append((75, ycard["domains"][0]["lines"], ["기준선에 가까운 보통입니다. 계산에 따라 판정이 달라질 수 있습니다.", "이 지역 안에는 지정 응급의료기관이 없습니다."]))
    tests.append((76, logic.gap_card(gap, "부산광역시", "중구")[0]["sido"], "부산광역시"))

    def notices(sido, sigungu):
        return logic.gap_notices(gap, logic.gap_card(gap, sido, sigungu)[0])
    tests.append((77, notices("전남광주통합특별시", "신안군"), []))
    tests.append((78, notices("서울특별시", "강남구"), []))
    tests.append((79, notices("경상북도", "울릉군"), ["주민이 3만 명보다 적어, 시설 한 곳 차이로 숫자가 크게 달라집니다."]))
    tests.append((80, notices("인천광역시", "제물포구"), ["이 구는 2026년에 새로 생겨, 일부 값은 옛 구의 값을 그대로 가져온 근사입니다."]))
    tests.append((81, notices("경상남도", "함안군"), ["노인돌봄 영역은 넉넉으로 나왔지만 '노인 만 명당 노인복지관 수' 값은 0입니다. 다른 지표가 높아 넉넉이 된 것입니다.", "의료거리는 차로 가는 시간 기준이라 넉넉으로 나왔습니다. 분만하려면 다른 지역으로 가야 합니다."]))
    tests.append((82, notices("경상남도", "거창군"), ["의료거리는 차로 가는 시간 기준이라 넉넉으로 나왔습니다. 분만하려면 다른 지역으로 가야 합니다."]))
    tests.append((83, notices("부산광역시", "중구"), ["면적이 좁아 거리 값이 거칠게 계산됐습니다.", "의료거리는 차로 가는 시간 기준이라 넉넉으로 나왔습니다. 분만하려면 다른 지역으로 가야 합니다."]))
    top = logic.top_lacking(gap)
    tests.append((84, [(r["sigungu"], r["lacking_count"]) for r in top[:4]], [("성주군", 6), ("김해시", 5), ("남구", 5), ("경주시", 5)]))
    tests.append((85, (len(top), top[9]["sigungu"]), (10, "포항시")))
    tests.append((86, len(logic.top_lacking(gap, 3)), 3))
    tests.append((87, top[0], {"sido": "경상북도", "sigungu": "성주군", "lacking_count": 6, "unsure_count": 0, "pop": 40178}))
    tests.append((88, logic.sido_regions(gap, "세종특별자치시"), [{"sido": "세종특별자치시", "sigungu": "세종시", "lacking_count": 2, "unsure_count": 0, "pop": 390618}]))
    incheon = logic.sido_regions(gap, "인천광역시")
    tests.append((89, (len(incheon), [r["sigungu"] for r in incheon[:3]]), (11, ["강화군", "검단구", "미추홀구"])))

    tests.append((90, logic.sido_regions(gap, "없는도"), []))
    tests.append((91, [logic.dot_color(n) for n in range(6)], ["#7f9fc5", "#7f9fc5", "#e67e22", "#e67e22", "#c0392b", "#c0392b"]))
    nat = logic.map_points(gap)
    tests.append((92, (nat["width"], nat["height"], len(nat["points"])), (1000, 1240, 230)))
    tests.append((93, nat["points"][0], {"x": 268, "y": 466, "color": "#7f9fc5", "sido": "충청남도", "sigungu": "공주시", "lacking_count": 0}))
    tests.append((94, nat["points"][-1], {"x": 490, "y": 597, "color": "#c0392b", "sido": "경상북도", "sigungu": "성주군", "lacking_count": 6}))
    seoul = logic.map_points(gap, "서울특별시")
    tests.append((95, (seoul["width"], seoul["height"], len(seoul["points"])), (1000, 826, 25)))
    tests.append((96, (seoul["points"][0], seoul["points"][-1]), ({"x": 950, "y": 460, "color": "#7f9fc5", "sido": "서울특별시", "sigungu": "강동구", "lacking_count": 1}, {"x": 239, "y": 587, "color": "#e67e22", "sido": "서울특별시", "sigungu": "영등포구", "lacking_count": 3})))
    tests.append((97, logic.map_points(gap, "세종특별자치시"), {"width": 1000, "height": 300, "points": [{"x": 500, "y": 150, "color": "#e67e22", "sido": "세종특별자치시", "sigungu": "세종시", "lacking_count": 2}]}))
    incheon_map = logic.map_points(gap, "인천광역시")
    tests.append((98, (incheon_map["height"], incheon_map["points"][-1]["sigungu"], incheon_map["points"][-1]["x"], incheon_map["points"][-1]["y"]), (478, "서해구", 889, 280)))
    tests.append((99, logic.map_points(gap, "없는도"), {"width": 1000, "height": 300, "points": []}))
    nat_svg = logic.build_map_svg(nat)
    tests.append((100, (nat_svg.startswith('<svg viewBox="0 0 1000 1240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="점 지도">'), nat_svg.endswith("</svg>")), (True, True)))
    tests.append((101, (nat_svg.count("<circle"), nat_svg.count("<a href="), nat_svg.count("<text")), (230, 230, 0)))
    tests.append((102, '<a href="/region?region=' + quote("전남광주통합특별시|신안군") + '">' in nat_svg, True))
    tests.append((103, '<circle cx="60" cy="853" r="9" fill="#c0392b"><title>전남광주통합특별시 신안군 · 부족 5개</title></circle>' in nat_svg, True))
    seoul_svg = logic.build_map_svg(seoul, True)
    tests.append((104, (seoul_svg.startswith('<svg viewBox="0 0 1000 826"'), seoul_svg.count("<circle"), seoul_svg.count("<text")), (True, 25, 25)))
    tests.append((105, '<circle cx="334" cy="713" r="22" fill="#e67e22"><title>서울특별시 관악구 · 부족 3개</title></circle>' in seoul_svg, True))
    tests.append((106, '<text x="362" y="723" font-size="30">관악구</text>' in seoul_svg, True))
    empty_svg = logic.build_map_svg(logic.map_points(gap, "없는도"), True)
    tests.append((107, (empty_svg.startswith('<svg viewBox="0 0 1000 300"'), empty_svg.endswith("</svg>"), empty_svg.count("<circle")), (True, True, 0)))
    jcard = logic.gap_card(gap, "인천광역시", "제물포구")[0]
    tests.append((108, logic.gap_fallback_summary(gcard), "신안군의 8개 영역 가운데 5개가 부족으로 나왔습니다. 부족한 영역은 의료거리, 노인돌봄, 영유아보육, 저소득, 주거입니다."))
    tests.append((109, logic.gap_fallback_summary(jcard), "제물포구의 8개 영역 가운데 부족으로 나온 영역은 없습니다."))
    tests.append((110, len(logic.gap_fallback_summary(gcard)) <= 200, True))
    tests.append((111, "8" in logic.gap_fallback_summary(jcard), True))
    tests.append((112, logic.is_safe_gap_summary(logic.gap_fallback_summary(gcard), gcard), True))

    tests.append((113, logic.is_safe_gap_summary(logic.gap_fallback_summary(jcard), jcard), True))
    tests.append((114, logic.is_safe_gap_summary("신안군은 8개 영역 가운데 5개가 부족합니다. 제때 가기 어려운 주민이 85.5%입니다.", gcard), True))
    tests.append((115, logic.is_safe_gap_summary("신안군은 8개 영역 가운데 5개가 부족합니다. 제때 가기 어려운 주민이 99%입니다.", gcard), False))
    tests.append((116, (logic.is_safe_gap_summary("재가노인복지시설이 0.84곳입니다.", gcard), logic.is_safe_gap_summary("재가노인복지시설이 0.841곳입니다.", gcard)), (True, False)))
    tests.append((117, (logic.is_safe_gap_summary("신안군은 아동돌봄이 부족합니다.", gcard), logic.is_safe_gap_summary("제물포구는 도서관이 부족합니다.", jcard)), (False, False)))
    tests.append((118, (logic.is_safe_gap_summary(None, gcard), logic.is_safe_gap_summary("  ", gcard)), (False, False)))
    tests.append((119, logic.is_safe_gap_summary("가" * 201, gcard), False))

    gprompt = logic.build_gap_prompt(gcard)
    tests.append((120, ("전남광주통합특별시 신안군" in gprompt, "- 부족한 영역 수: 5" in gprompt), (True, True)))
    tests.append((121, "- 부족한 영역: 의료거리, 노인돌봄, 영유아보육, 저소득, 주거" in gprompt, True))
    tests.append((122, "- 의료거리의 응급실·분만실·소아청소년과에 제때 가기 어려운 주민 비율: 85.5%" in gprompt, True))
    tests.append((123, "- 노인돌봄의 노인 만 명당 노인복지관 수: 0곳" in gprompt, True))
    tests.append((124, ("의료자원" in gprompt, "아동돌봄" in gprompt), (False, False)))
    tests.append((125, ("부족으로 나온 영역이 없다" in logic.build_gap_prompt(jcard), "[" in logic.build_gap_prompt(jcard)), (True, False)))
    tests.append((126, (logic.is_good_gap_summary(logic.gap_fallback_summary(gcard), gcard), logic.is_good_gap_summary(logic.gap_fallback_summary(jcard), jcard)), (True, True)))
    tests.append((127, (logic.is_good_gap_summary("x", gcard), logic.is_good_gap_summary("잘 모르겠습니다.", gcard), logic.is_good_gap_summary("신안군은 살기 좋은 곳입니다.", gcard)), (False, False, False)))
    tests.append((128, (logic.is_good_gap_summary("신안군은 8개 영역 가운데 5개가 부족합니다.", gcard), logic.is_good_gap_summary("신안군은 5개가 부족합니다.", gcard), logic.is_good_gap_summary("8개 영역 가운데 부족한 곳이 많습니다.", gcard)), (True, False, False)))
    tests.append((129, (logic.is_good_gap_summary("신안군은 8개 영역 가운데 5개가 부족합니다. 제때 가기 어려운 주민이 99%입니다.", gcard), logic.is_good_gap_summary("부족한 영역이 없습니다.", jcard)), (False, False)))
    tests.append((130, '<text x="922" y="470" font-size="30" text-anchor="end">강동구</text>' in seoul_svg, True))
    mpaths = logic.load_map_paths()
    mviews = logic.load_map_views()
    tests.append((131, (len(mpaths), sorted(mpaths[0].keys())), (230, ["d_high", "d_low", "label_x", "label_y", "sido", "sigungu"])))
    tests.append((132, (len(mviews), mviews["전국"], mviews["서울특별시"]["w"]), (17, {"name": "전국", "x": "0", "y": "0", "w": "1000", "h": "953"}, "60.5")))
    tests.append((133, [logic.area_color({"lacking_count": n}) for n in range(6)], ["#5b82b5", "#5b82b5", "#e67e22", "#e67e22", "#c0392b", "#c0392b"]))
    tests.append((134, [logic.area_color(sinan, d) for d in ("access", "medical", "child")], ["#c0392b", "#b7791f", "#b7791f"]))
    tests.append((135, logic.area_color({"level_library": "넉넉", "lacking_count": 5}, "library"), "#2e7d5b"))
    amap = logic.build_area_map_svg(gap, mpaths, mviews)
    tests.append((136, (amap.startswith('<svg viewBox="0 0 1000 953" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="시군구 색칠 지도">'), amap.endswith("</svg>")), (True, True)))
    tests.append((137, (amap.count("<path"), amap.count("<a href="), amap.count("<text")), (230, 230, 0)))
    tests.append((138, (amap.count('fill="#c0392b"'), amap.count('fill="#e67e22"'), amap.count('fill="#5b82b5"')), (42, 108, 80)))
    tests.append((139, ('<a href="/region?region=' + quote("전남광주통합특별시|신안군") + '">' in amap, 'stroke="#ffffff" stroke-width="3.00" fill-rule="evenodd"><title>전남광주통합특별시 신안군 · 부족 5개</title></path></a>' in amap), (True, True)))
    acc_map = logic.build_area_map_svg(gap, mpaths, mviews, "", "access")
    tests.append((140, [acc_map.count('fill="' + c + '"') for c in ("#c0392b", "#7a828c", "#b7791f", "#2e7d5b")], [34, 0, 35, 161]))
    seoul_area = logic.build_area_map_svg(gap, mpaths, mviews, "서울특별시")
    tests.append((141, (seoul_area.startswith('<svg viewBox="300.0 169.0 60.5 50.8"'), seoul_area.count("<path"), seoul_area.count("<text")), (True, 25, 25)))
    tests.append((142, '<text x="325.8" y="208.6" font-size="1.69" text-anchor="middle" fill="#ffffff" stroke="#1b1f24" stroke-width="0.42" paint-order="stroke" font-weight="700" pointer-events="none">관악구</text>' in seoul_area, True))
    tests.append((143, 'fill="#e67e22" stroke="#ffffff" stroke-width="0.18" fill-rule="evenodd"><title>서울특별시 관악구 · 부족 3개</title>' in seoul_area, True))
    hv = logic.home_view(gap, mpaths, mviews)
    tests.append((144, (hv["sido"], hv["domain"], hv["message"], len(hv["regions"]), len(hv["sido_list"]), len(hv["domains"])), ("", "", "지역을 선택해주세요", 10, 16, 9)))
    tests.append((145, (hv["legend"], hv["map_note"]), ([("#c0392b", "부족 4개 이상"), ("#e67e22", "부족 2~3개"), ("#5b82b5", "부족 0~1개")], "8개 영역 가운데 부족한 영역의 수로 칠했습니다. 구역을 누르면 그 지역으로 갑니다. 시설·인력의 공급을 견준 지도입니다. 주민의 어려움을 직접 잰 것이 아닙니다.")))
    tests.append((146, hv["map_svg"] == amap, True))
    hv2 = logic.home_view(gap, mpaths, mviews, "서울특별시", "library")
    tests.append((147, (hv2["sido"], hv2["domain"], hv2["message"], len(hv2["regions"]), hv2["regions"][0]["sigungu"]), ("서울특별시", "library", None, 25, "관악구")))
    tests.append((148, (hv2["legend"], hv2["map_note"]), ([("#c0392b", "부족"), ("#b7791f", "보통"), ("#2e7d5b", "넉넉")], "도서관 영역의 판정으로 칠했습니다. 부족 → 보통 → 넉넉 순서입니다. 구역을 누르면 그 지역으로 갑니다. 시설·인력의 공급을 견준 지도입니다. 주민의 어려움을 직접 잰 것이 아닙니다.")))
    tests.append((149, hv2["map_svg"] == logic.build_area_map_svg(gap, mpaths, mviews, "서울특별시", "library"), True))
    hv3 = logic.home_view(gap, mpaths, mviews, "없는도", "없는영역")
    tests.append((150, (hv3["sido"], hv3["domain"], hv3["message"], len(hv3["regions"])), ("", "", "등록된 지역 정보가 없습니다", 10)))
    # --- v6: 판정 영역 8개 + 도서관(참고), 참고값, 견준 자리, 요약 규칙
    cards = [logic.gap_card(gap, r["sido"], r["sigungu"])[0] for r in gap]
    tests.append((151, [d["key"] for d in logic.GAP_DOMAINS], ["access", "medical", "elder", "infant", "child", "disabled", "lowincome", "housing", "library"]))
    tests.append((152, ([d["key"] for d in logic.GAP_DOMAINS if not d["counted"]], logic.COUNTED_TOTAL), (["library"], 8)))
    tests.append((153, (sum(r["local_care_share"] is None for r in gap), all(r["public_rental_share"] is not None for r in gap)), (12, True)))
    tests.append((154, logic.standing_text({"basis_medical": "비슷한 지역 대비", "pct_medical": 62.0, "exp_pct_medical": 41.0}, "medical"), "전국 230곳 가운데 상위 62% 자리(작을수록 넉넉) · 비슷한 지역이라면 상위 41% 자리"))
    tests.append((155, (logic.standing_text({"basis_elder": "전국 대비", "pct_elder": 89.1, "exp_pct_elder": 50.0}, "elder"), logic.standing_text({}, "access")), ("전국 230곳 가운데 상위 89.1% 자리(작을수록 넉넉) · 전국 가운데는 상위 50% 자리", "")))
    tests.append((156, all(len(c["lacking_names"]) == c["lacking_count"] and "도서관" not in c["lacking_names"] for c in cards), True))
    darkest = logic.area_color({"lacking_count": 8})
    tests.append((157, sum(logic.area_color(r) == darkest for r in gap) <= 0.20 * len(gap), True))
    def prompt_follows_level(c):
        prompt = logic.build_gap_prompt(c)
        for d in c["domains"]:
            for i in d["items"]:
                shown = f"- {d['name']}의 {i['label']}: " in prompt
                if shown != (d["level"] == "부족" and d["counted"] and i["worse"]):
                    return False
        return "[" not in prompt and "도서관" not in prompt
    tests.append((158, all(prompt_follows_level(c) for c in cards), True))
    tests.append((159, (logic.is_safe_gap_summary("신안군은 [영역]이 부족합니다.", gcard), logic.is_safe_gap_summary("신안군은 도서관이 부족합니다.", gcard)), (False, False)))
    suwon = logic.gap_card(gap, "경기도", "수원시")[0]
    tests.append((160, [r["value"] for r in suwon["domains"][1]["refs"]][1:3], ["값 없음", "있음"]))
    tests.append((161, (suwon["mental"]["flag"], sum(c["mental"]["flag"] == "높음" for c in cards), all("±" in c["mental"]["note"] for c in cards)), ("", 37, True)))
    tests.append((162, gcard["domains"][6]["lines"], ["이 지역 안에는 사회복지관이 없습니다."]))
    tests.append((163, all(logic.is_good_gap_summary(logic.gap_fallback_summary(c), c) for c in cards), True))
    # --- v6: gap_text.py 를 직접 확인한다(자료 없이, 손으로 만든 입력)
    import gap_text
    tests.append((164, [gap_text.show_share(v) for v in (62.0, 26.3, 0.2, 100.0)], ["62", "26.3", "0.2", "100"]))
    tests.append((165, gap_text.standing_text({"basis_housing": "비슷한 지역 대비", "pct_housing": 97.6, "exp_pct_housing": 80.0}, "housing"), "전국 230곳 가운데 상위 97.6% 자리(작을수록 넉넉) · 비슷한 지역이라면 상위 80% 자리"))
    three = [{"a": 1.0, "n": 2.0}, {"a": 3.0, "n": 0.0}, {"a": None, "n": 1.0}]
    show = lambda v: f"<{v}>"
    tests.append((166, gap_text.ref_item(three, three[0], ("a", "이름", "%", "median", "꼬리"), show), {"label": "이름", "value": "<1.0>%", "note": "전국 중앙값(참고) <2.0>%", "tag": "꼬리"}))
    tests.append((167, gap_text.ref_item(three, three[2], ("a", "이름", "%", "median", ""), show), {"label": "이름", "value": "값 없음", "note": "", "tag": ""}))
    tests.append((168, [gap_text.ref_item(three, r, ("n", "곳", "", "has", ""), show)["value"] for r in three], ["있음", "없음", "있음"]))
    tests.append((169, (gap_text.ref_item(three, three[0], ("n", "곳", "곳", "count", ""), show), gap_text.ref_item(three, three[0], ("a", "값", "%", "plain", ""), show)), ({"label": "곳", "value": "2곳", "note": "", "tag": ""}, {"label": "값", "value": "<1.0>%", "note": "", "tag": ""})))
    people = [{"depress_pct": 5.0, "depress_se": 1.0, "depress_flag": "낮음"}, {"depress_pct": 7.0, "depress_se": 0.5, "depress_flag": ""}, {"depress_pct": None, "depress_se": None, "depress_flag": ""}]
    tests.append((170, gap_text.mental_ref(people, people[0], show), {"value": "<5.0>%", "note": "오차 ±<1.96> · 전국 중앙값(참고) <6.0>%", "flag": "낮음"}))
    tests.append((171, gap_text.mental_ref(people, people[2], show), {"value": "값 없음", "note": "", "flag": ""}))
    small = {"lacking_count": 1, "domains": [
        {"name": "가", "level": "부족", "counted": True, "items": [{"value": "1.5", "worse": True}, {"value": "9.9", "worse": False}]},
        {"name": "나", "level": "부족", "counted": False, "items": [{"value": "2.5", "worse": True}]},
        {"name": "다", "level": "넉넉", "counted": True, "items": [{"value": "3.5", "worse": True}]}]}
    tests.append((172, [(d["name"], i["value"]) for d, i in gap_text.lacking_items(small)], [("가", "1.5")]))
    tests.append((173, gap_text.summary_rules(small, 8), ({"8", "1", "1.5"}, ["나", "다"])))

    for num, actual, expected in tests:
        if actual == expected:
            passed += 1
        else:
            print(f"실패 {num}: 기대값 {expected}, 실제값 {actual}")

    total = len(tests)
    print(f"통과 {passed} / 전체 {total}")

if __name__ == "__main__":
    run_tests()