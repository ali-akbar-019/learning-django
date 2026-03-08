from django.urls import path
from . import views
urlpatterns=[
    path('hello', views.hello_world_view, name='hello_world' ),
    path('', views.hello_python_view, name='hello_python' ),
    path('html', views.hello_html_view, name='hello_html' ),
    path('helloname/<str:name>', views.hello_path, name='hello_name' ),
    path('helloquery', views.hello_query, name='hello_query' ),
    path('special', views.special_vew, name='special' ),
    path('submitendpoint', views.submit_example, name="submit_example"),
    path('postendpoint', views.post_example, name="post_example"),
    path('submitdjangoform', views.submit_django_form, name="django_form"),
    path('templating', views.template_view, name="template_example"),
    path('todos', views.todos_view, name="todos"),
    path('delete_todo/<int:todo_id>', views.delete_todo, name="delete_todo"),
    path('toggle_todo/<int:todo_id>', views.toggel_todo_done, name="update_todo"),
    path('person/<int:person_id>', views.person_details_view, name="person_details"),
]