import re

from django.test import SimpleTestCase
from django.urls import reverse

from .forms import AdminLoginForm, FacultyLoginForm, StudentLoginForm


class LoginPortalNavigationTests(SimpleTestCase):

    def assert_login_page(self, url_name, current_portal, other_portals):
        response = self.client.get(reverse(url_name))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["current_portal"], current_portal)

        content = response.content.decode()
        self.assertNotIn('class="login-navbar"', content)
        self.assertNotRegex(
            content,
            r'<h[1-6][^>]*>\s*Switch to Another Portal\s*</h[1-6]>',
        )

        portal_nav = re.search(
            r'<nav class="auth-portal-switch".*?</nav>',
            content,
            re.S,
        )
        self.assertIsNotNone(portal_nav)
        links = re.findall(
            r'data-portal="([^"]+)" href="([^"]+)"',
            portal_nav.group(),
        )
        self.assertEqual(
            links,
            [(portal, reverse(f"{portal}_login")) for portal in other_portals],
        )
        self.assertEqual(content.count('class="auth-portal-link"'), 2)

        self.assertContains(response, 'data-auth-shell', html=False)
        self.assertEqual(
            'data-auth-mode="register"' in content,
            current_portal == "student",
        )
        has_registration = current_portal == "student"
        self.assertEqual('data-auth-mode="login"' in content, has_registration)
        self.assertEqual(
            'action="{}"'.format(reverse("register")) in content,
            has_registration,
        )
        self.assertContains(response, 'name="username"', html=False)
        self.assertContains(response, 'name="password"', html=False)
        self.assertContains(response, 'name="csrfmiddlewaretoken"', html=False)
        self.assertContains(response, 'type="submit"', html=False)
        self.assertContains(response, 'data-password-toggle', html=False)
        self.assertContains(response, f'data-role-icon="{current_portal}"', html=False)
        self.assertContains(response, "WELCOME BACK!", html=False)
        self.assertEqual("HELLO, FRIEND!" in content, has_registration)
        if has_registration:
            for field_id in (
                "registration_username",
                "registration_college_email",
                "registration_password",
                "registration_password_confirm",
            ):
                self.assertContains(response, f'id="{field_id}"', html=False)
        self.assertIsInstance(
            response.context["form"],
            {
                "student": StudentLoginForm,
                "faculty": FacultyLoginForm,
                "admin": AdminLoginForm,
            }[current_portal],
        )
        return response

    def test_student_login_shows_faculty_and_admin_switches(self):
        response = self.assert_login_page(
            "student_login",
            "student",
            ("faculty", "admin"),
        )
        self.assertContains(
            response,
            f'href="{reverse("register")}"',
            html=False,
        )

    def test_faculty_login_shows_student_and_admin_switches(self):
        self.assert_login_page(
            "faculty_login",
            "faculty",
            ("student", "admin"),
        )

    def test_admin_login_shows_student_and_faculty_switches(self):
        response = self.assert_login_page(
            "admin_login",
            "admin",
            ("student", "faculty"),
        )
        self.assertNotContains(response, 'data-auth-mode="register"', html=False)

    def test_registration_route_uses_student_form_and_can_return_to_sign_in(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["current_portal"], "student")
        self.assertEqual(response.context["auth_mode"], "register")
        self.assertContains(response, "Create Account", html=False)
        self.assertContains(response, "Create Student Account", html=False)
        self.assertContains(response, 'action="{}"'.format(reverse("student_login")), html=False)
        self.assertContains(response, 'id="registration_password_confirm"', html=False)
        self.assertContains(response, 'data-start-mode="register"', html=False)
