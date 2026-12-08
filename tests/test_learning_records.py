from app.models.learning_record import LearningRecord
def test_patch_result_false(client,record,auth_headers):
    response=client.patch(f"/api/v1/learning_records/{record["id"]}",
        headers=auth_headers,
        json={"result": False}
    )
    assert response.status_code == 200
    assert response.json()["result"] is False
    assert response.json()["duration"] == 10

def test_other_user_cannot_access_record(client,auth_headers,other_auth_headers, record):
    url = f"/api/v1/learning_records/{record['id']}"

    response = client.get(url, headers=other_auth_headers)
    assert response.status_code == 404

    response=client.patch(url,headers=other_auth_headers, json={"result": False} )
    assert response.status_code==404

    response=client.delete(url,headers=other_auth_headers)
    assert response.status_code==404

    response=client.get(url,headers=auth_headers)
    assert response.status_code==200
    assert response.json()["result"] is True

def test_delete_records(client,auth_headers,record,db_session):
    url=f"/api/v1/learning_records/{record['id']}"
    response=client.delete(url,headers=auth_headers)
    assert response.status_code==204

    response = client.get(url, headers=auth_headers)
    assert response.status_code == 404

    deleted=db_session.get(LearningRecord,record["id"])
    assert deleted is None

def test_cannot_create_record_for_others_question(client, record, other_auth_headers):
    response = client.post(
        "/api/v1/learning_records/",
        json={"question_id": 1, "result": True, "duration": 5},
        headers=other_auth_headers,
    )
    assert response.status_code == 404

def test_other_user_cannot_access_question(client, auth_headers, other_auth_headers):
    res = client.post("/api/v1/questions/", json={"title": "q1", "subject": "math"}, headers=auth_headers)
    url = f"/api/v1/questions/{res.json()['id']}"