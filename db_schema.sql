-- =============================================
-- DARZI KHATA DATABASE SCHEMA
-- =============================================

-- 1. Customers Table
create table public.customers (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  name text not null,
  phone text unique,
  address text,
  balance numeric default 0, -- Positive = Udaar (Receivable), Negative = Advance (Payable)
  total_udaar numeric default 0,
  total_wasoli numeric default 0,
  updated_at timestamp with time zone default timezone('utc'::text, now())
);

-- 2. Measurements Table
create table public.measurements (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  customer_id uuid references public.customers(id) on delete cascade not null,
  type text not null, -- shalwar_kameez, pant_shirt, etc.
  -- Common fields
  lambai numeric,
  chaati numeric,
  kamar numeric,
  kandha numeric,
  bazoo numeric,
  gala numeric,
  teera numeric,
  daaman numeric,
  -- Specific fields
  shalwar_lambai numeric,
  paaincha numeric,
  ghutan numeric,
  raan numeric,
  seat numeric,
  mori numeric,
  design_notes text
);

-- 3. Karigars (Workers) Table
create table public.karigars (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  name text not null,
  phone text,
  specialty text default 'all', -- gents, ladies, coat_pant, all
  is_active boolean default true
);

-- 4. Orders Table
create table public.orders (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  order_number serial, -- Auto-incrementing simple ID for display
  customer_id uuid references public.customers(id) on delete cascade not null,
  karigar_id uuid references public.karigars(id) on delete set null,
  status text default 'pending', -- pending, cutting, stitching, finishing, ready, delivered
  item_type text not null,
  quantity integer default 1,
  description text,
  is_shop_cloth boolean default false, -- True if cloth provided by shop
  stitching_rate numeric default 0,
  cloth_rate numeric default 0,
  other_charges numeric default 0,
  discount numeric default 0,
  total_amount numeric generated always as (
    (stitching_rate + cloth_rate + other_charges - discount) * quantity
  ) stored,
  advance_paid numeric default 0,
  delivery_date date,
  completed_at timestamp with time zone
);

-- 5. Khata Entries (Ledger) Table
create table public.khata_entries (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  customer_id uuid references public.customers(id) on delete cascade not null,
  order_id uuid references public.orders(id) on delete set null,
  type text not null, -- udaar (debit/given), wasoli (credit/received)
  amount numeric not null,
  description text,
  balance_after numeric -- Snapshot of balance at that time
);

-- 6. Karigar Payments Table
create table public.karigar_payments (
  id uuid default gen_random_uuid() primary key,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  karigar_id uuid references public.karigars(id) on delete cascade not null,
  amount numeric not null,
  type text default 'salary', -- salary, per_piece, advance, bonus
  description text
);

-- =============================================
-- VIEWS & TRIGGERS
-- =============================================

-- View: Dashboard Stats
create or replace view public.dashboard_stats as
select
  (select coalesce(sum(amount), 0) from khata_entries 
   where type = 'wasoli' and created_at >= current_date) as aaj_ki_wasoli,
  (select coalesce(sum(balance), 0) from customers where balance > 0) as total_udaar_pending,
  (select count(*) from orders where status != 'delivered' and status != 'ready') as pending_orders,
  (select count(*) from orders where status = 'ready') as tayyar_orders;

-- View: Today's Deliveries
create or replace view public.today_deliveries as
select 
  o.id, o.order_number, o.status, o.item_type, o.quantity, o.total_amount,
  c.name as customer_name, c.phone as customer_phone
from orders o
join customers c on o.customer_id = c.id
where o.delivery_date = current_date and o.status != 'delivered';

-- Trigger to update customer balance on khata entry
create or replace function public.update_customer_balance()
returns trigger as $$
begin
  if NEW.type = 'udaar' then
    update customers set 
      balance = balance + NEW.amount,
      total_udaar = total_udaar + NEW.amount,
      updated_at = now()
    where id = NEW.customer_id;
  elsif NEW.type = 'wasoli' then
    update customers set 
      balance = balance - NEW.amount,
      total_wasoli = total_wasoli + NEW.amount,
      updated_at = now()
    where id = NEW.customer_id;
  end if;
  
  -- Update balance snapshot in the entry itself
  update khata_entries 
  set balance_after = (select balance from customers where id = NEW.customer_id)
  where id = NEW.id;
  
  return NEW;
end;
$$ language plpgsql;

create trigger on_khata_entry_created
after insert on public.khata_entries
for each row execute function public.update_customer_balance();
