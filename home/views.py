from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):

    peoples=[
        {'name':'Alice','age':30},
        {'name':'Bob','age':15},
        {'name':'Charlie','age':35},
        {'name':'Shobhit','age':17}
        ]
    # for pepole in peoples:
    #     print(pepole)
   
    return render(request,'index.html', context={'peoples':peoples})
# def home(request):
#     return HttpResponse("""<h1>Welcome to the Home Page!</h1>
#                        <p><a href="/success_page/">Go to Success Page</a></p>
#                         """)

def success_page(request):
    return HttpResponse("<h1>This is a success page!</h1>")