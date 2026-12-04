from app.models.user import User

def test_stats_user_not_found(client):
    response=client.get("/api/v1/learning_records/stats/", params={"user_id": 9999})
    assert response.status_code==404

def test_stats_values(client,user):
    response=client.post("/api/v1/questions/", json={"title": "q1", "subject": "math", "user_id": user.id})
    assert response.status_code==201
    question_id= response.json()["id"]

    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": True, "duration": 10})
    assert response.status_code==201
    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": True, "duration": 20})
    assert response.status_code==201
    response=client.post("/api/v1/learning_records/", json={"question_id": question_id, "result": False, "duration": 35})
    assert response.status_code==201

    response=client.get("/api/v1/learning_records/stats/", params={"user_id": user.id})
    assert response.status_code==200
    assert response.json()=={ "total_records": 3,
        "correct_count": 2,
        "incorrect_count": 1,
        "accuracy_rate": 66.67,
        "total_duration": 65,
        "average_duration": 21.67,
    }

def test_stats_no_records(client,user):
    response=client.get("/api/v1/learning_records/stats/",params={"user_id":user.id})   
    assert response.status_code == 200
    assert response.json() == {
        "total_records": 0,
        "correct_count": 0,
        "incorrect_count": 0,
        "accuracy_rate": 0.0,
        "total_duration": 0,
        "average_duration": 0.0,
    }
