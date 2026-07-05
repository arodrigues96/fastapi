from http import HTTPStatus


def test_read_root_deve_retornar_ok_e_ola_mundo(client):

    response = client.get('/')  # Act (ação)

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {'message': 'Hello World!'}


def test_create_user(client):

    response = client.post(
        '/users/',
        json={'username': 'andre', 'password': 'senhandre', 'email': 'test@andre.com'},
    )

    assert response.status_code == HTTPStatus.CREATED

    assert response.json() == {'username': 'andre', 'email': 'test@andre.com', 'id': 1}


def test_read_users(client):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [
            {
                'id': 1,
                'username': 'andre',
                'email': 'test@andre.com',
            }
        ]
    }


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'id': 1,
            'username': 'newandre',
            'email': 'newandre@dev.com',
            'password': 'senhandre',
        },
    )
    assert response.json() == {
        'id': 1,
        'username': 'newandre',
        'email': 'newandre@dev.com',
    }


def test_update_inexistent_user(client):
    response = client.put(
        '/users/2',
        json={
            'id': 1,
            'username': 'fail',
            'email': 'fail@test.com',
            'password': 'failpassword',
        },
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User Not Found'}


def test_delete_user(client):

    response = client.delete('/users/1')

    assert response.json() == {'message': 'User deleted!'}


def test_delete_inexistent_user(client):

    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User Not Found'}
