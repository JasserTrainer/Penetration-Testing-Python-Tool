from contextlib import nullcontext
from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from django.views.decorators.csrf import csrf_exempt
import pymongo
from cryptography.fernet import Fernet
import cryptocode
import json
import secrets
import string
from bson import json_util
from django.shortcuts import redirect
from bson.objectid import ObjectId
import random
from django.contrib import messages
import datetime
from django.core.mail import EmailMessage, get_connection
from django.conf import settings
#Fingure Print
from django.contrib.auth import login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
import hashlib
import requests
from django.shortcuts import render, get_object_or_404

#Page 1
def Login(request):
        template3 = loader.get_template('login.html')
        return HttpResponse(template3.render())
#Login_Request
@csrf_exempt
def LoginOperation(request):
   if request.method == 'POST':
        login_data = request.POST.dict()
        username = login_data.get("username")
        password = login_data.get("password")
        myclient = pymongo.MongoClient("mongodb+srv://jasser:LwW8voPerkSpzPw8@clusterone.cwb9y.mongodb.net/SiteTester?retryWrites=true&w=majority")
        mydb = myclient["SiteTester"]
        mycol = mydb["Users"]
        myquery = { "email":username}
        mydoc = mycol.find(myquery)#list
        for x in mydoc:
            request.session['fav'] = x['email']
            if x['email'] == username and x['password'] == hash_password(password):
                return redirect("http://127.0.0.1:8000/MyHistories/")
        return redirect("http://127.0.0.1:8000/Login/")
   
def generate_random_password(length=12):
    # Define the character sets based on password policy
    uppercase_letters = string.ascii_uppercase
    lowercase_letters = string.ascii_lowercase
    digits = string.digits
    special_characters = "!@#$%^&*()_-+=<>?/{}[]|"

    # Ensure that the password includes at least one character from each set
    password = [
        secrets.choice(uppercase_letters),
        secrets.choice(lowercase_letters),
        secrets.choice(digits),
        secrets.choice(special_characters),
    ]

    # Fill the remaining length with random characters
    remaining_length = length - len(password)
    all_characters = uppercase_letters + lowercase_letters + digits + special_characters
    password.extend(secrets.choice(all_characters) for _ in range(remaining_length))

    # Shuffle the characters to make the password more random
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)
#Page 2
def Register(request):
    template4 = loader.get_template('Register.html')
    return HttpResponse(template4.render())
def hash_password(password):
    # Use SHA-512 for hashing
    sha512 = hashlib.sha512()

    # Update the hash object with the password bytes
    sha512.update(password.encode('utf-8'))

    # Get the hexadecimal representation of the hash
    hashed_password = sha512.hexdigest()

    return hashed_password
#Register_Request
@csrf_exempt
def Register_Request(request):
   if request.method == 'POST':
        register_data = request.POST.dict()
        username = register_data.get("email")
        password = register_data.get("password")
        name = register_data.get("username")
        phone = register_data.get("phone")
        cpassword = register_data.get("cpassword")
        #Encryiption
        #encKey =cryptocode.encrypt(username,"passwordManager")
        #encpassword = cryptocode.encrypt(password,"passwordManager")
        encKey =hash_password(username)
        encpassword = hash_password(password)
        myclient = pymongo.MongoClient("mongodb+srv://jasser:LwW8voPerkSpzPw8@clusterone.cwb9y.mongodb.net/SiteTester?retryWrites=true&w=majority")
        mydb = myclient["SiteTester"]
        mycol = mydb["Users"]
        if cpassword == password:
            myquery = { "email":username}
            mydoc = mycol.find(myquery)
            mydict = { "email": username, "password": encpassword,"phone":phone,"Full Name" : name,"EncryiptionKey" : encKey}
            x = mycol.insert_one(mydict)
            return redirect("http://127.0.0.1:8000/Login/")
        else :
            return redirect("http://127.0.0.1:8000/Register/")
#Page 4
def MyHistories(request):
    if request.session['fav'] != "" :
        template7 = loader.get_template('MyHistories.html')
        myclient = pymongo.MongoClient("mongodb+srv://jasser:LwW8voPerkSpzPw8@clusterone.cwb9y.mongodb.net/SiteTester?retryWrites=true&w=majority")
        mydb = myclient["SiteTester"]
        mycol = mydb["Sites"]
        myquery = {"owner":request.session['fav']}
        colection = mycol.find(myquery)
        return render(request,'MyHistories.html',{
            'accounts': colection
            })
    else :
        return redirect("http://127.0.0.1:8000/Login/")
        
#Page 5
def AddNewAccounts(request):
    if request.session['fav'] != "" :
        #print(request.session['fav'])
        template8 = loader.get_template('AddNewAccounts.html')
        return HttpResponse(template8.render())
    else :
        return redirect("http://127.0.0.1:8000/Login/")
    
@csrf_exempt
def AddingAccount(request):
    if request.method == 'POST':
        addingAccount = request.POST.dict()
        name = addingAccount.get("accountName")
        typee = addingAccount.get("accountType")
        accountURL = addingAccount.get("accountURL")
        
        # Connect to MongoDB
        myclient = pymongo.MongoClient(
            "mongodb+srv://jasser:LwW8voPerkSpzPw8@clusterone.cwb9y.mongodb.net/SiteTester?retryWrites=true&w=majority"
        )
        mydb = myclient["SiteTester"]
        mycol = mydb["Sites"]
        
        # Insert account details into MongoDB
        myAccount = {
            "accountName": name,
            "accountType": typee,
            "accountURL": accountURL,
            "ranKey":random.randint(0,99999),
            "Date": datetime.datetime.now(),
            "owner":request.session['fav']
        }
        x = mycol.insert_one(myAccount)
        
        # ZAP API setup
        zap_api_url = "http://localhost:8080"
        api_key = "cqlcv082rlrucdmkscoffhae5i"
        
        try:
            # Spider the site
            spider_api_url = f"{zap_api_url}/JSON/spider/action/scan/?url={accountURL}&apikey={api_key}"
            spider_result = requests.get(spider_api_url).json()
            # Scan the site
            scan_api_url = f"{zap_api_url}/JSON/ascan/action/scan/?url={accountURL}&recurse=true&apikey={api_key}"
            scan_result = requests.get(scan_api_url).json()
            # Fetch alerts
            api_url_fetch = (
                f"{zap_api_url}/JSON/core/view/alerts/"
                f"?baseurl={accountURL}&start=0&count=250&apikey={api_key}"
            )
            alerts = requests.get(api_url_fetch).json()
            alerts_length = len(alerts.get('alerts', []))
            print(f"Number of alerts: {alerts_length}")

            # Prepare view model for rendering
            view_model = {
                'site': accountURL,
                'alerts': alerts
            }
            print(alerts)
            return render(request, 'scan_result.html', view_model)

        except requests.RequestException as e:
            return JsonResponse(
                {'error': f"Error interacting with ZAP API: {str(e)}"},
                status=500
            )
#Logout_Funactionality
@csrf_exempt
def Logout(request):
    request.session['fav']=""
    print(request.session['fav'])
    return redirect("http://127.0.0.1:8000/Login/")
#RemoveAccount
def RemoveAccount(request, num):
    myclient = pymongo.MongoClient("mongodb+srv://jasser:LwW8voPerkSpzPw8@clusterone.cwb9y.mongodb.net/SiteTester?retryWrites=true&w=majority")
    mydb = myclient["SiteTester"]
    mycol = mydb["Sites"]
    myquery = { "ranKey": num ,"owner":request.session['fav']}
    mycol.delete_one(myquery)
    return redirect("http://127.0.0.1:8000/MyHistories/")