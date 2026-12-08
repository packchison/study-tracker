def test_stats_without_token(client):
    response=client.get("/api/v1/learning_records/stats/")
    assert response.status_code==401

def test_stats_values(client,auth_headers):
    response=client.post("/api/v1/questions/", json={"title": "q1", "subject": "math"},headers=auth_headers)
    assert response.status_code==201
    question_id= response.json()["id"]

    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": True, "duration": 10},headers=auth_headers)
    assert response.status_code==201
    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": True, "duration": 20},headers=auth_headers)
    assert response.status_code==201
    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": False, "duration": 35},headers=auth_headers)
    assert response.status_code==201

    response=client.get("/api/v1/learning_records/stats/", headers=auth_headers)
    assert response.status_code==200
    assert response.json()=={ "total_records": 3,
        "correct_count": 2,
        "incorrect_count": 1,
        "accuracy_rate": 66.67,
        "total_duration": 65,
        "average_duration": 21.67,
    }

def test_stats_no_records(client,auth_headers):
    response=client.get("/api/v1/learning_records/stats/",headers=auth_headers)   
    assert response.status_code == 200
    assert response.json() == {
        "total_records": 0,
        "correct_count": 0,
        "incorrect_count": 0,
        "accuracy_rate": 0.0,
        "total_duration": 0,
        "average_duration": 0.0,
    }
