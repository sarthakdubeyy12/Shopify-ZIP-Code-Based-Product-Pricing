#!/usr/bin/env python3
"""
Test Shopify API connection

This script tests the connection to your Shopify store using the API credentials
configured in the .env file.

Usage:
    python scripts/test_shopify_connection.py
"""

import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()


def test_shopify_connection():
    """Test connection to Shopify store and retrieve products."""
    
    print("=" * 60)
    print("  Shopify API Connection Test")
    print("=" * 60)
    print()
    
    # Get credentials from environment
    store_name = os.getenv("SHOPIFY_STORE_NAME")
    access_token = os.getenv("SHOPIFY_ACCESS_TOKEN")
    api_version = os.getenv("SHOPIFY_API_VERSION", "2024-01")
    client_id = os.getenv("SHOPIFY_CLIENT_ID")
    
    # Validate credentials
    print("📋 Checking Configuration...")
    print()
    
    if not store_name:
        print("❌ SHOPIFY_STORE_NAME not configured in .env")
        return False
    print(f"✅ Store Name: {store_name}")
    
    if not access_token:
        print("⚠️  SHOPIFY_ACCESS_TOKEN not configured in .env")
        print("   You need to complete Step 3 in SHOPIFY_SETUP.md")
        return False
    print(f"✅ Access Token: {access_token[:10]}...")
    
    if not client_id:
        print("❌ SHOPIFY_CLIENT_ID not configured in .env")
        return False
    print(f"✅ Client ID: {client_id}")
    
    print(f"✅ API Version: {api_version}")
    print()
    
    # Test 1: Get shop information
    print("🧪 Test 1: Fetching Shop Information...")
    shop_url = f"https://{store_name}.myshopify.com/admin/api/{api_version}/shop.json"
    headers = {
        "X-Shopify-Access-Token": access_token,
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(shop_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        shop_data = response.json()
        shop = shop_data.get("shop", {})
        
        print("✅ Successfully connected to Shopify!")
        print(f"   Store: {shop.get('name', 'Unknown')}")
        print(f"   Domain: {shop.get('domain', 'Unknown')}")
        print(f"   Email: {shop.get('email', 'Unknown')}")
        print(f"   Currency: {shop.get('currency', 'USD')}")
        print()
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to connect to Shopify shop: {e}")
        print()
        return False
    
    # Test 2: Get products
    print("🧪 Test 2: Fetching Products...")
    products_url = f"https://{store_name}.myshopify.com/admin/api/{api_version}/products.json"
    
    try:
        response = requests.get(products_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        products_data = response.json()
        products = products_data.get("products", [])
        
        print(f"✅ Found {len(products)} product(s)")
        print()
        
        if products:
            print("📦 Products:")
            for product in products:
                product_id = product.get("id")
                title = product.get("title")
                status = product.get("status")
                
                # Get first variant price
                variants = product.get("variants", [])
                price = variants[0].get("price") if variants else "N/A"
                
                print(f"   • {title}")
                print(f"     ID: {product_id}")
                print(f"     Price: ${price}")
                print(f"     Status: {status}")
                print()
        else:
            print("⚠️  No products found in store")
            print("   Create a product following Step 4 in SHOPIFY_SETUP.md")
            print()
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch products: {e}")
        print()
        return False
    
    # Test 3: Check specific product if configured
    product_id = os.getenv("SHOPIFY_PRODUCT_ID")
    if product_id:
        print("🧪 Test 3: Fetching Specific Product...")
        product_url = f"https://{store_name}.myshopify.com/admin/api/{api_version}/products/{product_id}.json"
        
        try:
            response = requests.get(product_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            product_data = response.json()
            product = product_data.get("product", {})
            
            print(f"✅ Product found: {product.get('title')}")
            print(f"   ID: {product.get('id')}")
            print(f"   Handle: {product.get('handle')}")
            
            variants = product.get("variants", [])
            if variants:
                print(f"   Variants: {len(variants)}")
                for variant in variants:
                    print(f"     - {variant.get('title')}: ${variant.get('price')}")
            print()
            
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Could not fetch product ID {product_id}: {e}")
            print("   Make sure SHOPIFY_PRODUCT_ID is correct")
            print()
    
    # Summary
    print("=" * 60)
    print("  ✅ Connection Test Complete")
    print("=" * 60)
    print()
    print("Next Steps:")
    print("1. If no products found, create one in Shopify Admin")
    print("2. Copy the product ID from the URL")
    print("3. Add SHOPIFY_PRODUCT_ID to .env file")
    print("4. Run this test again to verify")
    print()
    
    return True


if __name__ == "__main__":
    try:
        success = test_shopify_connection()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
