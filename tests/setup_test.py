def test_setup(cursor):
    expected = 3521001
    res = cursor.execute('SELECT COUNT(*) AS count FROM raw')
    row = res.fetchone()
    assert row['count'] == expected
