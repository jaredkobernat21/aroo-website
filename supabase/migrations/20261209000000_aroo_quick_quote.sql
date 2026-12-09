-- Quick quote from the home hero bar: zip + number of dogs + phone or email.
-- Name and service type become optional; dogs accepts any count 1-99 (old rows keep '3+').
alter table aroo_service_requests alter column first_name drop not null;
alter table aroo_service_requests alter column service_type drop not null;
alter table aroo_service_requests drop constraint if exists aroo_service_requests_dogs_check;
alter table aroo_service_requests add constraint aroo_service_requests_dogs_check
  check (dogs = '3+' or dogs ~ '^[1-9][0-9]?$');
