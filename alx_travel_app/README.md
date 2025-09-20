# ALX Travel App 0x03 - Celery Background Tasks with RabbitMQ

This project extends the ALX Travel App with Celery background task processing using RabbitMQ as the message broker. The main feature is an email notification system that sends booking confirmations asynchronously without blocking the main request-response cycle.

## Features

- **Background Task Processing**: Asynchronous task processing using Celery with RabbitMQ
- **Email Notifications**: Automated booking confirmation emails sent asynchronously
- **Payment Processing**: Secure payment processing using Chapa API
- **Payment Verification**: Real-time payment status verification
- **Payment Email Notifications**: Automated email notifications for payment confirmations and failures
- **Admin Interface**: Comprehensive admin interface for managing payments
- **API Documentation**: Swagger/OpenAPI documentation

## Project Structure

```
alx_travel_app_0x03/
├── alx_travel_app/
│   ├── alx_travel_app/
│   │   ├── __init__.py
│   │   ├── celery.py          # Celery configuration with RabbitMQ
│   │   ├── settings.py        # Django settings with Celery and RabbitMQ config
│   │   ├── urls.py           # Main URL configuration
│   │   └── wsgi.py
│   ├── listings/
│   │   ├── models.py         # Payment model and existing models
│   │   ├── views.py          # Payment API endpoints and BookingViewSet
│   │   ├── serializers.py    # Payment serializers
│   │   ├── urls.py           # Listing, payment, and ViewSet URLs
│   │   ├── admin.py          # Admin interface for payments
│   │   └── tasks.py          # Celery tasks for email notifications
│   ├── manage.py
│   └── requirement.txt       # Updated dependencies with RabbitMQ support
└── README.md
```

## Installation and Setup

### 1. Clone and Setup Environment

```bash
# Navigate to the project directory
cd alx_travel_app_0x03/alx_travel_app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirement.txt
```

### 2. Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# Chapa API Configuration
CHAPA_SECRET_KEY=CHASECK_TEST-your-test-secret-key
CHAPA_PUBLIC_KEY=CHAPUBK_TEST-your-test-public-key
CHAPA_BASE_URL=https://api.chapa.co/v1

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@alxtravel.com

# Celery Configuration (RabbitMQ)
CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
CELERY_RESULT_BACKEND=rpc://

# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### 3. Database Setup

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 4. Start Services

```bash
# Start RabbitMQ (required for Celery)
# On Ubuntu/Debian:
sudo systemctl start rabbitmq-server

# On macOS with Homebrew:
brew services start rabbitmq

# On Windows:
# Download and install RabbitMQ from https://www.rabbitmq.com/download.html

# Start Celery worker (in a new terminal)
celery -A alx_travel_app worker --loglevel=info

# Start Django development server
python manage.py runserver
```

## API Endpoints

### Listings
- `GET /listings/` - List all listings
- `GET /listings/{id}/` - Get specific listing

### Bookings
- `POST /bookings/` - Create a new booking (requires authentication)
- `GET /bookings/` - List user's bookings (ViewSet)
- `GET /bookings/{id}/` - Get specific booking (ViewSet)
- `PUT /bookings/{id}/` - Update booking (ViewSet)
- `DELETE /bookings/{id}/` - Delete booking (ViewSet)

### Payments
- `POST /payments/initiate/` - Initiate payment with Chapa
- `POST /payments/verify/` - Verify payment status
- `GET /payments/{payment_reference}/` - Get payment status
- `GET /payments/user/` - Get user's payment history

### API Documentation
- `GET /swagger/` - Swagger UI documentation

## Payment Workflow

### 1. Create Booking
```json
POST /bookings/
{
    "listing": 1,
    "start_date": "2024-02-01",
    "end_date": "2024-02-05",
    "guests": 2
}
```

### 2. Initiate Payment
```json
POST /payments/initiate/
{
    "booking_id": 1,
    "amount": "500.00",
    "currency": "ETB",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone_number": "+251911234567"
}
```

Response:
```json
{
    "payment_reference": "uuid-here",
    "checkout_url": "https://checkout.chapa.co/checkout/...",
    "status": "pending",
    "message": "Payment initiated successfully"
}
```

### 3. Verify Payment
```json
POST /payments/verify/
{
    "payment_reference": "uuid-here"
}
```

## Models

### Payment Model
- `payment_reference`: Unique UUID for the payment
- `booking`: One-to-one relationship with Booking
- `amount`: Payment amount
- `currency`: Payment currency (default: ETB)
- `status`: Payment status (pending, completed, failed, cancelled)
- `chapa_transaction_id`: Chapa's transaction reference
- `chapa_checkout_url`: Chapa checkout URL
- `payment_method`: Payment method used
- `failure_reason`: Reason for payment failure
- Timestamps: `created_at`, `updated_at`, `completed_at`

## Chapa API Integration

### Configuration
The app is configured to work with Chapa's sandbox environment for testing. Update the environment variables with your actual Chapa API keys for production.

### Supported Features
- Payment initialization
- Payment verification
- Transaction status tracking
- Webhook support (callback URLs)
- Custom payment pages

## Email Notifications

The app sends automated emails for:
- **Booking Confirmation**: When a new booking is created (sent asynchronously)
- **Payment Confirmation**: When payment is successfully completed
- **Payment Failure**: When payment fails or is cancelled

All emails are sent asynchronously using Celery with RabbitMQ to avoid blocking the API response and improve performance.

## Testing

### Test Background Task Flow
1. Create a listing
2. Create a booking using the BookingViewSet (triggers email confirmation)
3. Check that email is sent asynchronously
4. Test payment flow:
   - Initiate payment with test data
   - Use Chapa's test payment methods
   - Verify payment status

### Test Data
Use Chapa's test credentials and test payment methods for development and testing.

## Admin Interface

Access the admin interface at `/admin/` to:
- View and manage all payments
- Monitor payment statuses
- View transaction details
- Manage listings and bookings

## Security Considerations

- API keys are stored in environment variables
- Payment data is encrypted in transit
- User authentication required for payment operations
- Payment verification prevents duplicate processing

## Production Deployment

For production deployment:
1. Update environment variables with production Chapa API keys
2. Configure proper email settings
3. Set up RabbitMQ for Celery
4. Configure proper database (PostgreSQL recommended)
5. Set `DEBUG=False`
6. Configure proper CORS settings
7. Set up SSL certificates

## Troubleshooting

### Common Issues
1. **Celery not working**: Ensure RabbitMQ is running
2. **Email not sending**: Check email configuration and Celery worker status
3. **Payment verification failing**: Verify Chapa API keys
4. **CORS errors**: Check CORS settings in settings.py
5. **RabbitMQ connection issues**: Check RabbitMQ service status and connection settings

### Logs
Check Django logs and Celery logs for detailed error information.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is part of the ALX Software Engineering program.

## Support

For support, please contact the development team or refer to the Chapa API documentation.


## Celery Background Tasks

This project implements asynchronous background task processing using Celery with RabbitMQ as the message broker. The main features include:

### Key Components

1. **Celery Configuration** (`alx_travel_app/celery.py`):
   - Configured to use RabbitMQ as the message broker
   - Auto-discovers tasks from all Django apps
   - Includes debug task for testing

2. **Background Tasks** (`listings/tasks.py`):
   - `send_booking_confirmation_email`: Sends booking confirmation emails asynchronously
   - `send_payment_confirmation_email`: Sends payment confirmation emails
   - `send_payment_failure_email`: Sends payment failure notifications

3. **BookingViewSet** (`listings/views.py`):
   - Implements CRUD operations for bookings
   - Triggers email confirmation task upon booking creation using `delay()`
   - Ensures non-blocking email sending

### How It Works

1. When a user creates a booking through the BookingViewSet
2. The `perform_create` method saves the booking and triggers the email task
3. The email task is queued in RabbitMQ and processed by Celery workers
4. The API response is returned immediately without waiting for email sending
5. Email is sent asynchronously in the background

This approach improves user experience by providing instant feedback while handling time-consuming operations like email sending in the background.

Last updated: January 2025
