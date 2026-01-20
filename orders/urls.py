from django.urls import path
from . import views

urlpatterns= [
    path('',views.ListView.as_view(), name='index'),
    path('details/<int:pk>',views.DetailView.as_view(), name='details'),
    path('create/',views.CreateView.as_view(), name='create_orders'),
    path('update/<int:pk>',views.UpdateView.as_view(), name='update'),
    path('delete/<int:pk>',views.DeleteView.as_view(), name='delete')
]