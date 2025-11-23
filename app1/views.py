from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return HttpResponse("Hello, welcome to the index page!")
def about(request):
    return HttpResponse("This is the about page.")
def contact(request):
    return HttpResponse("This is the contact page.")
def services(request):
    return HttpResponse("This is the services page.")
def home(request):
    return HttpResponse("Welcome to the home page!")
def info(request):
    return HttpResponse("This is the info page.")
def help(request):
    return HttpResponse("This is the help page.")
def faq(request):
    return HttpResponse("This is the FAQ page.")
def profile(request):
    return HttpResponse("This is the profile page.")
def settings(request):
    return HttpResponse("This is the settings page.")
def dashboard(request):
    return HttpResponse("This is the dashboard page.")
def reports(request):
    return HttpResponse("This is the reports page.")