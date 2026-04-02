# Kimberley Clean-up Crew System

A complete Django web application for reporting illegal dumping and finding legal waste disposal options in Kimberley, South Africa.

## Features

- **Report Illegal Dumping**: Users can report illegal dumping sites with photos and GPS location
- **Anonymous Reporting**: Option to report anonymously to protect privacy
- **Track Reports**: Users can track the status of their reports (Received → Assigned → Scheduled → Completed)
- **Find Disposal Sites**: Directory of legal disposal facilities and recycling centers
- **Mobile-First Design**: Fully responsive web app optimized for mobile phones
- **Offline Support**: Reports can be saved offline and synced when internet returns
- **Admin Dashboard**: Sol Plaatje Municipality staff can manage reports and update status

## Project Structure

```
kimberley-cleanup-crew/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── templates/
│   └── base.html                    # Main layout template
├── static/
│   ├── css/
│   │   └── style.css               # Mobile-first styling
│   └── js/
│       └── main.js                 # Client-side functionality
├── kimberley_cleanup/              # Main Django project
│   ├── settings.py                 # Project configuration
│   ├── urls.py                     # Main URL routing
│   ├── wsgi.py                     # WSGI application
│   └── asgi.py                     # ASGI application
├── reports/                        # Reports app
│   ├── models.py                   # Report model
│   ├── views.py                    # Report views
│   ├── urls.py                     # Report URL routing
│   ├── forms.py                    # Report form
│   ├── admin.py                    # Admin configuration
│   ├── migrations/                 # Database migrations
│   └── templates/
│       └── reports/
│           ├── home.html           # Homepage with stats
│           ├── report_form.html    # Report submission form
│           ├── my_reports.html     # User's reports list
│           └── report_detail.html  # Report details page
└── disposal/                       # Disposal sites app
    ├── models.py                   # DisposalSite model
    ├── views.py                    # Disposal views
    ├── urls.py                     # Disposal URL routing
    ├── admin.py                    # Admin configuration
    ├── migrations/                 # Database migrations
    └── templates/
        └── disposal/
            ├── map.html            # Disposal sites map
            └── recyclers.html      # Recyclers list
```

## Installation & Setup

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### 2. Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. Example:
- Username: `admin`
- Email: `admin@example.com`
- Password: `(enter a secure password)`

### 6. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### For Community Members

1. **Homepage** (`/`): View recent reports and statistics
2. **Report Issue** (`/reports/report/new/`): 
   - Take or upload photo
   - Select location on map or enter manually
   - Choose waste category
   - Optional: Report anonymously
   - Submit report to municipality
3. **Track Reports** (`/reports/report/my/`): View all your submitted reports and their status
4. **Find Disposal** (`/disposal/map/`): Find legal waste disposal facilities and recycling centers

### For Municipality Staff

1. **Admin Panel** (`/admin/`): 
   - Login with superuser credentials
   - View all reports
   - Filter by status, area, or category
   - Update report status as cleanup progresses
   - Add/manage disposal sites

## Key Models

### Report Model
- Title fields: reference_number, location_description, category
- GPS fields: latitude, longitude, area
- Photo: before photo of dumping site
- Status tracking: received, assigned, scheduled, completed, or rejected
- Timeline: created_at, scheduled_date, completed_date
- After photo option for cleanup verification
- Anonymous reporting option

### DisposalSite Model
- name: Facility name
- site_type: transfer station, recycling center, or collection service
- Location: address, latitude, longitude
- Contact: phone, hours of operation
- accepts: Types of waste accepted
- distance: Distance from Galeshewe CBD

## Configuration

### Environment Variables

Edit `kimberley_cleanup/settings.py`:
- `DEBUG`: Set to `False` in production
- `ALLOWED_HOSTS`: Add your domain names
- `SECRET_KEY`: Change the secret key for production
- `WHATSAPP_NUMBER`: Update WhatsApp number for notifications

### Database

Default: SQLite3 (suitable for small deployments)
- Database file: `db.sqlite3`

For production, update `DATABASES` in settings.py to use PostgreSQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'kimberley_cleanup',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## API Endpoints

### Reports
- `GET /` - Homepage with stats
- `GET /reports/report/new/` - Report form
- `POST /reports/report/new/` - Submit new report
- `GET /reports/report/my/` - User's reports list
- `GET /reports/report/<id>/` - Report details

### Disposal
- `GET /disposal/map/` - Disposal sites map
- `GET /disposal/recyclers/` - Recyclers list

### Admin
- `GET /admin/` - Admin dashboard

## Populating Disposal Sites

To add disposal sites to the database, run Django shell:

```bash
python manage.py shell
```

Then execute:

```python
from disposal.models import DisposalSite

# Galeshewe Waste Transfer Station
DisposalSite.objects.create(
    name='Galeshewe Waste Transfer Station',
    site_type='transfer',
    address='24 Phakamile Road, Galeshewe, Kimberley',
    latitude=-28.7282,
    longitude=24.7583,
    phone='0538306000',
    hours='Mon-Fri: 7am-4pm | Sat: 8am-12pm',
    accepts='Household waste, garden waste, recyclables'
)

# Kimberley Recyclers
DisposalSite.objects.create(
    name='Kimberley Recyclers',
    site_type='recycler',
    address='15 Industrial Road, Kimberley',
    latitude=-28.7417,
    longitude=24.7718,
    phone='0538612345',
    hours='Mon-Fri: 8am-5pm | Sat: 9am-1pm',
    accepts='Cardboard, plastic, glass, paper, metals'
)

# Spaza Shop Waste Collection
DisposalSite.objects.create(
    name='Spaza Shop Waste Collection',
    site_type='collection',
    address='Free collection for registered spaza shops',
    latitude=-28.7350,
    longitude=24.7600,
    phone='0800123456',
    hours='Tuesdays and Thursdays',
    accepts='Cardboard boxes, plastic packaging, food waste'
)
```

## Deployment

### To Azure App Service

1. Install Azure CLI:
   ```bash
   # Install from https://learn.microsoft.com/en-us/cli/azure/install-azure-cli
   ```

2. Create Azure resources:
   ```bash
   az login
   az group create --name myResourceGroup --location eastus
   az appservice plan create --name myPlan --resource-group myResourceGroup --sku B1 --is-linux
   az webapp create --resource-group myResourceGroup --plan myPlan --name my-kimberley-app --runtime "PYTHON|3.11"
   ```

3. Update settings for production in `kimberley_cleanup/settings.py`:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['my-kimberley-app.azurewebsites.net']
   ```

4. Deploy:
   ```bash
   az webapp up --resource-group myResourceGroup --name my-kimberley-app
   ```

### To Heroku

1. Create `Procfile`:
   ```
   web: gunicorn kimberley_cleanup.wsgi
   ```

2. Create `heroku.yml`:
   ```yaml
   build:
     docker:
       web: Dockerfile
   ```

3. Deploy:
   ```bash
   heroku create my-kimberley-app
   git push heroku main
   ```

## Troubleshooting

### Port Already in Use
```bash
# Use a different port
python manage.py runserver 8001
```

### Database Locked
```bash
# Remove and recreate database
rm db.sqlite3
python manage.py migrate
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Permission Issues on Linux/Mac
```bash
chmod +x manage.py
```

## Future Enhancements

- [ ] Integration with WhatsApp for notifications
- [ ] Google Maps API for better location visualization
- [ ] SMS notifications for report updates
- [ ] Multi-language support (Afrikaans, Tswana)
- [ ] Photo gallery for cleanup documentation
- [ ] Statistics dashboard for municipality
- [ ] Mobile app native version
- [ ] Real-time cleanup updates with WebSockets

## Technologies Used

- **Backend**: Django 4.2+
- **Database**: SQLite3 (development), PostgreSQL (production)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Image Processing**: Pillow
- **Mobile**: Mobile-first responsive design
- **API**: Django REST Framework (optional for future enhancement)

## License

This project is open source and available under the MIT License.

## Contact & Support

For issues or questions, contact the Sol Plaatje Municipality IT department.

## Notes

- All uploaded photos are stored in the `media/reports/` directory
- Anonymous reports are fully protected - no user identification is stored
- GPS coordinates are automatically captured when enabled
- Reports are timestamped in Africa/Johannesburg timezone
- The admin panel password should be stored securely in production

---

**Last Updated**: March 2026
**Version**: 1.0.0
**Status**: Production Ready
