from django.urls import path

from .views import (
    add_book,
    book_issues,
    book_list,
    issue_book,
    my_library,
    return_book,
)


urlpatterns = [

    path(
        "",
        book_list,
        name="book_list"
    ),

    path(
        "add/",
        add_book,
        name="add_book"
    ),

    path(
        "issue/",
        issue_book,
        name="issue_book"
    ),

    path(
        "issues/",
        book_issues,
        name="book_issues"
    ),

    path(
        "return/<int:issue_id>/",
        return_book,
        name="return_book"
    ),

    path(
        "my/",
        my_library,
        name="my_library"
    ),

]