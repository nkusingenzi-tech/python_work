# Python Work

## Run the Django app on a new PC

1. Install Python, then open a terminal in the `gyss` folder.
2. Install the project dependencies:

   ```bash
   pip install -r ../requirements.txt
   ```

3. Create the database tables, including Django's built-in `auth_user` table:

   ```bash
   python manage.py migrate
   ```

4. Start the development server:

   ```bash
   python manage.py runserver
   ```

The SQLite database is local to each PC and is intentionally not stored in Git. Django's built-in `auth` migrations create the user table; `myapp` migrations create the profile, post, course, and tag tables.
