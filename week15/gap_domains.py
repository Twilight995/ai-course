TAG_PUBLIC = "공공 운영"
TAG_FUNDED = "공적 재원·민간 운영"
TAG_MIXED = "보험·민간 포함"
TAG_SURVEY = "표본조사(오차 있음)"
COUNTED_TOTAL = 8

GAP_DOMAINS = [
    {
        "key": "access",
        "name": "의료거리",
        "counted": True,
        "items": [
            ("access_pct", "응급실·분만실·소아청소년과에 제때 가기 어려운 주민 비율", "%", TAG_MIXED)
        ],
        "refs": []
    },
    {
        "key": "medical",
        "name": "의료자원",
        "counted": True,
        "items": [
            ("doctors_per_1k", "주민 천 명당 의사 수", "명", TAG_MIXED),
            ("clinic_per_10k", "주민 만 명당 의원 수", "곳", TAG_MIXED),
            ("pharmacy_per_10k", "주민 만 명당 약국 수", "곳", TAG_MIXED),
            ("pediatric_per_child_10k", "아동 만 명당 소아청소년과 수", "곳", TAG_MIXED),
            ("obgyn_per_100k", "주민 십만 명당 산부인과 수", "곳", TAG_MIXED)
        ],
        "refs": [
            ("unmet_care_3y", "필요한 진료를 받지 못한 주민 비율(세 해 평균)", "%", "median", TAG_SURVEY),
            ("local_care_share", "진료를 사는 지역 안에서 받은 비율", "%", "plain", ""),
            ("public_hospital_n", "공공병원", "", "has", ""),
            ("health_center_n", "보건소·보건지소·보건진료소", "곳", "count", "")
        ]
    },
    {
        "key": "elder",
        "name": "노인돌봄",
        "counted": True,
        "items": [
            ("home_care_per_old_1k", "노인 천 명당 재가노인복지시설 수", "곳", TAG_FUNDED),
            ("care_seats_per_old_1k", "노인 천 명당 장기요양 입소정원", "명", TAG_FUNDED),
            ("senior_center_per_old_10k", "노인 만 명당 노인복지관 수", "곳", TAG_FUNDED)
        ],
        "refs": [
            ("alone_old_pct", "혼자 사는 노인 가구 비율", "%", "plain", ""),
            ("dementia_center_n", "치매안심센터", "", "has", "")
        ]
    },
    {
        "key": "infant",
        "name": "영유아보육",
        "counted": True,
        "items": [
            ("daycare_seats_per_infant_100", "영유아 백 명당 어린이집 정원", "명", TAG_FUNDED),
            ("public_daycare_seat_share", "국공립 어린이집 정원 비율", "%", TAG_PUBLIC)
        ],
        "refs": []
    },
    {
        "key": "child",
        "name": "아동돌봄",
        "counted": True,
        "items": [
            ("child_center_per_child_10k", "아동 만 명당 지역아동센터 수", "곳", TAG_FUNDED),
            ("care_center_per_child_10k", "아동 만 명당 다함께돌봄센터 수", "곳", TAG_FUNDED)
        ],
        "refs": []
    },
    {
        "key": "disabled",
        "name": "장애인",
        "counted": True,
        "items": [
            ("disabled_fac_per_disabled_1k", "등록장애인 천 명당 장애인 시설 수", "곳", TAG_FUNDED)
        ],
        "refs": [
            ("disabled_center_n", "장애인복지관", "", "has", "")
        ]
    },
    {
        "key": "lowincome",
        "name": "저소득",
        "counted": True,
        "items": [
            ("welfare_center_per_recipient_10k", "기초수급자 만 명당 사회복지관 수", "곳", TAG_FUNDED)
        ],
        "refs": [
            ("basic_rate", "주민 가운데 기초수급자 비율", "%", "plain", ""),
            ("selfhelp_center_n", "지역자활센터", "", "has", "")
        ]
    },
    {
        "key": "housing",
        "name": "주거",
        "counted": True,
        "items": [
            ("public_rental_share", "세 들어 사는 주거급여 수급가구 가운데 공공임대에 사는 비율", "%", TAG_PUBLIC)
        ],
        "refs": [
            ("housing_benefit_per_1k", "주민 천 명당 주거급여 수급가구", "가구", "median", ""),
            ("old_house_pct", "지은 지 오래된 주택 비율", "%", "median", "")
        ]
    },
    {
        "key": "library",
        "name": "도서관",
        "counted": False,
        "items": [
            ("lib_per_100k", "주민 십만 명당 공공도서관 수", "곳", TAG_PUBLIC),
            ("librarians_per_100k", "주민 십만 명당 사서 수", "명", TAG_PUBLIC)
        ],
        "refs": []
    }
]
