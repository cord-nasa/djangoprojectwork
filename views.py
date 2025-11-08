from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from CordApp.models import *

# Create your views here.

class LoginPage(View):
    def get(self, request):
        return render(request, "login.html")
    def post (self, request):
        username =request.POST['username']
        password = request.POST['password']
        try:
            login_obj=LoginTable.objects.get(Username=username,Password=password)
            if login_obj.UserType=='admin':
                return HttpResponse('''<script>alert("Welcome to Admin Panel");window.location="/adminhome";</script>''')
        except LoginTable.DoesNotExist:
                return HttpResponse('''<script>alert("Invalid Credentials");window.location="/";</script>''')

    
class viewuserpage(View):
    def get(self, request):
        user_obj = UserTable.objects.all()
        return render(request, "user.html", {'val': user_obj})

class ApproveUser(View):
    def get(self, request, lid):
        login_obj = LoginTable.objects.get(id=lid)
        login_obj.UserType = "user"
        login_obj.save()
        return redirect('viewuserpage')

class RejectUser(View):
    def get(self, request, lid):
        login_obj = LoginTable.objects.get(id=lid)
        login_obj.UserType = "reject"
        login_obj.save()
        return redirect('viewuserpage')

class viewbookingpage(View):
    def get(self, request):
        booking_obj = BookingTable.objects.all() 
        return render(request, "viewbooking.html", {'val': booking_obj})
    
class viewcomplaintpage(View):
    def get(self, request):
        complaints_obj = ComplaintsTable.objects.all()
        return render(request, "viewcomplaint.html",{'val': complaints_obj})
    
class SendReply(View):
    def post(self, request, cid):
        complaints_obj = ComplaintsTable.objects.get(id=cid)
        complaints_obj.Reply = request.POST['reply']
        complaints_obj.save()
        return redirect('viewcomplaintpage')
    
class viewfeedbackpage(View):
    def get(self, request):
        feedback_obj = FeedbackTable.objects.all()
        return render(request, "viewfeedback.html",{'val': feedback_obj})

class viewtrippage(View):
    def get( self, request):
        payment_obj = PaymentTable.objects.all()
        return render(request, "viewtrip.html",{'val': payment_obj})
    
class adminhome(View):
    def get( self, request):
        admin_obj = TravelRouteTable.objects.all()
        return render(request, "admin_home.html",{'val': admin_obj})
    
