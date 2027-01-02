CUSTOMIZING ADMIN PANEL – PROJECT SETUP
=======================================

Folder structure:
Customizing Admin Panel/
    myenv/       (create the Python virtual environment here)
    myproject/   (Django project; contains manage.py)

IMPORTANT:
The ZIP contains the myenv folder as a placeholder, not a prebuilt
virtual environment. A virtual environment must be created on your
Windows computer using the Python installed there.

STEPS
-----
1. Extract the ZIP file.
2. Open the outer "Customizing Admin Panel" folder in VS Code.
3. Open Terminal in VS Code. Confirm the terminal is in this outer folder.
4. Create the virtual environment:

       py -m venv myenv

5. Activate it:

       .\myenv\Scripts\activate

6. Move into the Django project folder:

       cd myproject

7. Install Django:

       pip install -r requirements.txt

8. Apply database migrations:

       python manage.py migrate

9. Create an admin account:

       python manage.py createsuperuser

10. Start the server:

       python manage.py runserver

11. Open in your browser:

       http://127.0.0.1:8000/admin/

Log in and open the Devices section. You can add records and test
the list display, search, filters, ordering, pagination and editing.

DJANGO SHELL
------------
Stop the server with Ctrl+C, then, while inside the myproject folder:

       python manage.py shell

Import the model:

       from base.models import Devices

Try:

       Devices.objects.create(name='Laptop', price=50000)
       Devices.objects.all()

Exit:

       exit()
