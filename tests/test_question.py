def test_other_user_cannnot_access_question(client,auth_headers,other_auth_headers):
    questions=client.post("/api/v1/questions/",json={"title": "q1", "subject": "math"},headers=auth_headers)
    assert questions.status_code==201
    url = f"/api/v1/questions/{questions.json()['id']}"
    
    response = client.get(url, headers=other_auth_headers)
    assert response.status_code == 404

    response= client.put(url,json={"title": "q2", "subject": "english"},headers=other_auth_headers)
    assert response.status_code == 404
    
    response=client.patch(url,headers=other_auth_headers, json={"title": "hacked"} )
    assert response.status_code==404

    response=client.delete(url,headers=other_auth_headers)
    assert response.status_code==404
    
    response=client.get(url,headers=auth_headers)
    assert response.status_code==200
    assert response.json()["title"] == "q1"
    assert response.json()["subject"] == "math"
    
def test_create_and_list_questions(client,auth_headers,other_auth_headers):
    for title in ["q1","q2"]:
        questions=client.post("/api/v1/questions/",json={
        "title":title,"subject":"math"
        },headers=auth_headers)
        assert questions.status_code==201

    other_questions=client.post("/api/v1/questions/",json={"title":"q3","subject":"math"},headers=other_auth_headers)
    assert other_questions.status_code==201

    response=client.get("/api/v1/questions/",headers=auth_headers)
    assert response.status_code==200
    assert {q["title"] for q in response.json()} == {"q1","q2"}

    response=client.get("/api/v1/questions/",headers=other_auth_headers)
    assert response.status_code==200
    assert {q["title"] for q in response.json()} == {"q3"}