def test_total_votes_cast(validate_count_from_sql_file):
    validate_count_from_sql_file(
        file_path="./sql/total_votes_cast.sql",
        expected=3521001
    )

def test_total_counties(validate_count_from_sql_file):
  validate_count_from_sql_file(
        file_path="./sql/total_counties.sql",
        expected=5
    )

def test_total_candidates(validate_count_from_sql_file):
  validate_count_from_sql_file(
        file_path="./sql/total_candidates.sql",
        expected=3
    )

def test_votes_by_county(validate_dict_from_sql_file):
    validate_dict_from_sql_file(
        file_path="./sql/total_votes_county.sql",
        expected={
            "Jefferson": 697203,
            "Kennedy": 104566,
            "Lincoln": 348658,
            "Roosevelt": 104617,
            "Washington": 2265957
        },
        type="county"
    )

def test_votes_by_candidate(validate_dict_from_sql_file):
    validate_dict_from_sql_file(
        file_path="./sql/total_votes_candidate.sql",
        expected={
            "Brown": 492940,
            "Kitzhaber": 809830,
            "Roberts": 2218231
        },
        type="candidate"
    )

def test_winner(validate_dict_from_sql_file):
    validate_dict_from_sql_file(
        file_path="./sql/total_votes.sql",
        expected={
            "Roberts": 2218231
        },
        type="the winner"
    )
