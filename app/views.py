from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages 
from django.http import HttpResponse 
from django.template import loader
from loans.models import Loan


def home(request):
    """Render the home page"""
    template = loader.get_template('homePage.html')

    return HttpResponse(template.render())

# SIGN UP LOGIC 
def signup_view(request):
    if request.method == 'POST':

        # Grab the credentials the user typed in the html form
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('passsword')

        # check if user already exists
        if User.objects.filter(username=username).exists():
            messages.error(request,'That username is already taken.')
            return redirect('signup')

        #Create a user (This process automatically hashes the password)
        user = User.objects.create_user(username=username,email=email,password=password)
        user.save()

        messages.success(request,'Account created successfully, Please login.')
        return redirect('login')

    return render(request,'signuppage.html')

# LOG IN LOGIC
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if the entered credntials match the credentials in the database
        user = authenticate(request,username=username,password=password)

        # did we find a matching user
        if user is not None:
            # check is user is admin or normal user 
            if user.is_superuser:
                # if yes hand them there room key (creates a session cookie)
                login(request,user)
                print('logged in as an admin user')
                return redirect('admin_dashboard')
            else:
                # if yes then hand them there room key (creates a session cookie)
                login(request,user)
                print('logged in as a normal user ')
                return redirect('dashboard')
        else:
            # if no user was found, show an error
            messages.error(request,'Wrong username or password.')

    return render(request,'loginpage.html')


# NORMAL USER DASHBOARD LOGIC
@login_required(login_url='login')
def dashboard_view(request):
    return render(request,'dashboard.html')

#ADMIN USER DASHBOARD LOGIC
@login_required(login_url='login')
def admin_dashboard_view(request):
    loans = Loan.objects.all().values()
    context = {
        "loans": loans
    }
    return render(request,'admin_dashboard.html',context)

# LOGOUT LOGIC 
def logout_view(request):

    # destroys the session cookie
    logout(request)
    print("logged out successfully.")
    return redirect('login')

# TESTING LOGIC
def testing(request):
    """testing view"""
    template = loader.get_template('testing.html')
    mydata = Loan.objects.filter(loan_amount=1350.0).values()
    context = {
        "mydata": mydata,
    }

    return HttpResponse(template.render(context,request))
