from app.models.learning_record import LearningRecord
def test_patch_result_false(client,user,record):
    response=client.patch(f"/api/v1/learning_records/{record["id"]}",
        params={"user_id": user.id},
        json={"result": False}
    )
    assert response.status_code == 200
    assert response.json()["result"] is False
    assert response.json()["duration"] == 10

def test_other_user_cannot_access_record(client, user, other_user, record):
    url = f"/api/v1/learning_records/{record['id']}"

    response = client.get(url, params={"user_id": other_user.id})
    assert response.status_code == 404

    response=client.patch(url,params={"user_id": other_user.id}, json={"result": False} )
    assert response.status_code==404

    response=client.delete(url,params={"user_id": other_user.id})
    assert response.status_code==404

    response=client.get(url,params={"user_id": user.id})
    assert response.status_code==200
    assert response.json()["result"] is True

def test_delete_records(client,user,record,db_session):
    url=f"/api/v1/learning_records/{record['id']}"
    response=client.delete(url,params={"user_id":user.id})
    assert response.status_code==204

    response = client.get(url, params={"user_id": user.id})
    assert response.status_code == 404

    deleted=db_session.get(LearningRecord,record["id"])
    assert deleted is None