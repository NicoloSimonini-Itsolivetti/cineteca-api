from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import Movie, StreamingChannel

User = get_user_model()


class CinetecaApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='mario',
            email='mario@esempio.it',
            password='PasswordSicura123!',
        )
        self.other_user = User.objects.create_user(
            username='luigi',
            email='luigi@esempio.it',
            password='PasswordSicura456!',
        )
        self.admin_user = User.objects.create_superuser(
            username='admin',
            email='admin@esempio.it',
            password='AdminPassword789!',
        )
        self.channel = StreamingChannel.objects.create(name='RaiPlay')
        self.movie = Movie.objects.create(
            title='Nuovo Cinema Paradiso',
            subtitle='Versione integrale',
            director='Giuseppe Tornatore',
            description='Un classico del cinema italiano ambientato in Sicilia.',
            owner=self.user,
            streaming_channel=self.channel,
        )

    def authenticate_as(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

    def test_unauthenticated_access_rejected(self):
        response = self.client.get('/api/v1/movies/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_login_and_logout(self):
        login_res = self.client.post(
            '/api/v1/dj-rest-auth/login/',
            {'username': 'mario', 'password': 'PasswordSicura123!'},
            format='json',
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        self.assertIn('key', login_res.data)

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {login_res.data['key']}")
        logout_res = self.client.post('/api/v1/dj-rest-auth/logout/')
        self.assertEqual(logout_res.status_code, status.HTTP_200_OK)

        after_logout = self.client.get('/api/v1/movies/')
        self.assertEqual(after_logout.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_registration_creates_user_and_token(self):
        res = self.client.post(
            '/api/v1/dj-rest-auth/registration/',
            {
                'username': 'giulia',
                'email': 'giulia@esempio.it',
                'password1': 'NuovaPassword123!',
                'password2': 'NuovaPassword123!',
            },
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn('key', res.data)

    def test_movie_crud_and_owner_assignment(self):
        self.authenticate_as(self.user)
        create_res = self.client.post(
            '/api/v1/movies/',
            {
                'title': 'Ladri di biciclette',
                'subtitle': 'Capolavoro neorealista',
                'director': 'Vittorio De Sica',
                'description': 'Un padre e un figlio attraversano Roma.',
                'streaming_channel': self.channel.id,
            },
            format='json',
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_res.data['owner'], self.user.id)
        self.assertEqual(create_res.data['streaming_channel'], self.channel.id)

        movie_id = create_res.data['id']
        update_res = self.client.put(
            f'/api/v1/movies/{movie_id}/',
            {
                'title': 'Ladri di biciclette',
                'subtitle': 'Edizione restaurata',
                'director': 'Vittorio De Sica',
                'description': 'Un padre e un figlio attraversano Roma.',
                'streaming_channel': self.channel.id,
            },
            format='json',
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)
        self.assertEqual(update_res.data['subtitle'], 'Edizione restaurata')

        delete_res = self.client.delete(f'/api/v1/movies/{movie_id}/')
        self.assertEqual(delete_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_non_owner_cannot_modify_or_delete_movie(self):
        self.authenticate_as(self.other_user)
        get_res = self.client.get(f'/api/v1/movies/{self.movie.id}/')
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        patch_res = self.client.patch(
            f'/api/v1/movies/{self.movie.id}/',
            {'title': 'Titolo modificato'},
            format='json',
        )
        self.assertEqual(patch_res.status_code, status.HTTP_403_FORBIDDEN)

        del_res = self.client.delete(f'/api/v1/movies/{self.movie.id}/')
        self.assertEqual(del_res.status_code, status.HTTP_403_FORBIDDEN)

    def test_streaming_channels_admin_only_write(self):
        self.authenticate_as(self.user)
        list_res = self.client.get('/api/v1/streaming-channels/')
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)

        forbidden_res = self.client.post(
            '/api/v1/streaming-channels/',
            {'name': 'MUBI'},
            format='json',
        )
        self.assertEqual(forbidden_res.status_code, status.HTTP_403_FORBIDDEN)

        self.authenticate_as(self.admin_user)
        created_res = self.client.post(
            '/api/v1/streaming-channels/',
            {'name': 'MUBI'},
            format='json',
        )
        self.assertEqual(created_res.status_code, status.HTTP_201_CREATED)

    def test_openapi_schema_endpoint(self):
        self.authenticate_as(self.user)
        res = self.client.get(reverse('schema'))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
