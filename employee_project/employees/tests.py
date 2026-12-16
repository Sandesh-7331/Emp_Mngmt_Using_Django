from django.test import TestCase
from django.urls import reverse
from .models import Employee


class EmployeeWebViewsTests(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            name='Sandesh Patil',
            email='sandesh@gmail.com',
            department='IT',
            salary='75000.00',
        )

    def test_root_redirects_to_employee_directory(self):
        response = self.client.get('/')

        self.assertRedirects(response, reverse('employee_list'))

    def test_employee_list_displays_employee_and_actions(self):
        response = self.client.get(reverse('employee_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.employee.name)
        self.assertContains(response, reverse('employee_add'))
        self.assertContains(
            response,
            reverse('employee_edit', args=[self.employee.pk]),
        )

    def test_employee_can_be_created(self):
        response = self.client.post(
            reverse('employee_add'),
            {
                'name': 'Sandesh Patil',
                'email': 'jamie@example.com',
                'department': 'Operations',
                'salary': '62000.50',
            },
        )

        self.assertRedirects(response, reverse('employee_list'))
        self.assertTrue(
            Employee.objects.filter(email='jamie@example.com').exists()
        )

    def test_employee_can_be_updated(self):
        response = self.client.post(
            reverse('employee_edit', args=[self.employee.pk]),
            {
                'name': 'Alex Morgan',
                'email': 'alex@example.com',
                'department': 'Product',
                'salary': '80000.00',
            },
        )

        self.assertRedirects(response, reverse('employee_list'))
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.department, 'Product')

    def test_employee_can_be_deleted(self):
        response = self.client.get(
            reverse('employee_delete', args=[self.employee.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.employee.name)

        response = self.client.post(
            reverse('employee_delete', args=[self.employee.pk])
        )

        self.assertRedirects(response, reverse('employee_list'))
        self.assertFalse(Employee.objects.filter(pk=self.employee.pk).exists())


class EmployeeApiTests(TestCase):
    def test_api_lists_and_creates_employees(self):
        list_url = reverse('api_employee_list')
        response = self.client.get(list_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

        response = self.client.post(
            list_url,
            {
                'name': 'Taylor Reed',
                'email': 'taylor@example.com',
                'department': 'Finance',
                'salary': '68000.00',
            },
            content_type='application/json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['name'], 'Taylor Reed')
        self.assertTrue(
            Employee.objects.filter(email='taylor@example.com').exists()
        )
