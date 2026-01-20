-- Add missing columns to products table for unstitched products
ALTER TABLE products 
ADD COLUMN IF NOT EXISTS price_type ENUM('total', 'per_meter') DEFAULT NULL,
ADD COLUMN IF NOT EXISTS price_per_meter DECIMAL(10,2) DEFAULT NULL,
ADD COLUMN IF NOT EXISTS length_in_meters DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN IF NOT EXISTS stitch_charges DECIMAL(10,2) DEFAULT 0.00,
ADD COLUMN IF NOT EXISTS description TEXT DEFAULT NULL;