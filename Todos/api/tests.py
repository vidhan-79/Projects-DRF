from django.contrib.auth.models import User
from rest_framework.test import APITestCase


class TaskNumberTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username='alice', password='test-password')
        self.bob = User.objects.create_user(username='bob', password='test-password')

    def create_task(self, user, title):
        self.client.force_authenticate(user=user)
        response = self.client.post('/todos/', {'title': title, 'description': 'Example'}, format='json')
        self.assertEqual(response.status_code, 201)
        return response.data['task_number']

    def test_independent_numbers_and_isolation(self):
        self.assertEqual(self.create_task(self.alice, 'Alice first'), 1)
        self.assertEqual(self.create_task(self.bob, 'Bob first'), 1)
        self.assertEqual(self.create_task(self.alice, 'Alice second'), 2)
        self.client.force_authenticate(user=self.bob)
        self.assertEqual(self.client.get('/todos/1/').data['title'], 'Bob first')
        self.assertEqual(self.client.get('/todos/2/').status_code, 404)
        self.assertEqual(self.client.patch('/todos/2/', {'completed': True}).status_code, 404)
        self.assertEqual(self.client.delete('/todos/2/').status_code, 404)

    def test_deleted_numbers_are_not_reused(self):
        self.assertEqual(self.create_task(self.alice, 'First'), 1)
        self.assertEqual(self.client.delete('/todos/1/').status_code, 204)
        self.assertEqual(self.create_task(self.alice, 'Second'), 2)

    def test_number_is_read_only(self):
        self.create_task(self.alice, 'First')
        response = self.client.patch('/todos/1/', {'task_number': 99}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['task_number'], 1)
