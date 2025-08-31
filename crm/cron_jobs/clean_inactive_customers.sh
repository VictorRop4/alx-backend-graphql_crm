#!/bin/bash

# Navigate to the Django project root (adjust path if needed)
cd "$(dirname "$0")/../.."

# Run the cleanup using Django's shell
deleted_count=$(python3 manage.py shell -c "
import sys
from datetime import timedelta
from django.utils import timezone
from crm.models import Customer

cutoff = timezone.now() - timedelta(days=365)
qs = Customer.objects.filter(order__isnull=True, created_at__lt=cutoff)
count = qs.count()
qs.delete()
print(count)
" 2>/dev/null)

# Log output with timestamp
echo \"$(date '+%Y-%m-%d %H:%M:%S') - Deleted $deleted_count inactive customers\" >> /tmp/customer_cleanup_log.txt
0 2 * * 0 /absolute/path/to/crm/cron_jobs/clean_inactive_customers.sh

