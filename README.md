For Setting Up and run server in localhost=>

step1 : clone repository
step2:inside the repository folder you need to create the env file to run app - for that from flightServer folder cut requirements.txt and paste into cloned parent folder
step3: run command in CMD in following order=> pip install virtualenv => py -m venv env(to create env)=>pip install -r requirements.txt(to install packages)
step4: pip install django djangorestframework django-cors-headers
step5:activate env => env\Scripts\activate
step6:now you can run server,ru command in the order=> cd flightServer => py manage.py runserver
