
from django.urls import path

from CordApp.views import *



urlpatterns = [
    path('',LoginPage.as_view(), name='LoginPage'),
    path('viewuserpage',viewuserpage.as_view(), name='viewuserpage'),
    path('ApproveUser/<int:lid>',ApproveUser.as_view(), name='ApproveUser'),
    path('RejectUser/<int:lid>',RejectUser.as_view(), name='RejectUser'),
    path('viewbookingpage',viewbookingpage.as_view(),name='viewbookingpage'),
    path('viewcomplaintpage',viewcomplaintpage.as_view(),name='viewcomplaintpage'),
    path('SendReply/<int:cid>',SendReply.as_view(),name='SendReply'),
    path('viewfeedbackpage',viewfeedbackpage.as_view(),name='viewfeedbackpage'),
    path('viewtrippage',viewtrippage.as_view(),name='viewtrippage'),
    path('adminhome',adminhome.as_view(),name='adminhome'),


]
