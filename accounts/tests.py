import re

from django.test import SimpleTestCase
from django.urls import reverse


class LoginPortalNavigationTests(SimpleTestCase):

    def assert_login_page(self, url_name, current_portal, other_portals):
        response = self.client.get(reverse(url_name))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["current_portal"], current_portal)

        content = response.content.decode()
        navbar = re.search(r'<nav class="login-navbar".*?</nav>', content, re.S)
        self.assertIsNotNone(navbar)
        self.assertNotRegex(
            navbar.group(),
            r'href="[^"]*accounts/(student|faculty|admin)-login/',
        )

        switch = re.search(
            r'<section class="portal-switch".*?</section>',
            content,
            re.S,
        )
        self.assertIsNotNone(switch)
        links = re.findall(
            r'data-portal="([^"]+)" href="([^"]+)"',
            switch.group(),
        )
        self.assertEqual(
            links,
            [(portal, reverse(f"{portal}_login")) for portal in other_portals],
        )

        self.assertContains(response, '<form method="post">', html=False)
        self.assertContains(response, 'name="username"', html=False)
        self.assertContains(response, 'name="password"', html=False)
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
        response = self.assert_login_page(
            "faculty_login",
            "faculty",
            ("student", "admin"),
        )
        self.assertContains(
            response,
            f'href="{reverse("register")}?role=faculty"',
            html=False,
        )

    def test_admin_login_shows_student_and_faculty_switches(self):
        self.assert_login_page(
            "admin_login",
            "admin",
            ("student", "faculty"),
        )
