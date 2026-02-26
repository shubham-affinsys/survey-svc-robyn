import json
import copy
from typing import List, Dict, Any
import os

def read_json_file(file_path: str) -> List[Dict[Any, Any]]:
    """
    Read JSON file and return list of products
    
    Args:
        file_path: Path to the JSON file
    
    Returns:
        List of product dictionaries
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            # Handle both direct list and nested structure
            if isinstance(data, list):
                return data
            elif isinstance(data, dict) and 'products' in data:
                return data['products']
            else:
                print(f"Warning: Unexpected JSON structure in {file_path}")
                return []
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        return []
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {file_path}: {e}")
        return []
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return []

def write_json_file(file_path: str, data: List[Dict[Any, Any]], indent: int = 2) -> bool:
    """
    Write list of products to JSON file
    
    Args:
        file_path: Path to output JSON file
        data: List of product dictionaries
        indent: JSON indentation (default: 2)
    
    Returns:
        Boolean indicating success
    """
    try:
        dir_name = os.path.dirname(file_path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=indent, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error writing to {file_path}: {e}")
        return False

def filter_and_transform_products(source_list: List[Dict], start_key_number: int = 1) -> List[Dict]:
    """
    Filter products based on conditions and transform product keys
    
    Args:
        source_list: List of product dictionaries
        start_key_number: Starting number for new product keys (default: 105)
    
    Returns:
        List of filtered and transformed products
    """
    filtered_products = []
    current_key_number = start_key_number
    
    for product in source_list:
        if 'product_metadata' not in product:
            continue
            
        if product.get('product_metadata', {}).get('product_category') == 'ntb' or product.get('product_metadata', {}).get('scheme_type') == 'TERM DEPOSIT':
            new_product = copy.deepcopy(product)
            
            new_product['product_key'] = f"JT{current_key_number:03d}"
            new_product['product_metadata']['account_type'] = 'Joint'
            current_key_number += 1
            
            filtered_products.append(new_product)
    
    return filtered_products

def process_json_files(input_file: str, output_file: str, start_key_number: int = 1) -> int:
    """
    Read from input JSON file, filter and transform products, write to output JSON file
    
    Args:
        input_file: Path to input JSON file
        output_file: Path to output JSON file
        start_key_number: Starting number for new product keys
    
    Returns:
        Number of products processed
    """
    print(f"Reading from: {input_file}")
    source_products = read_json_file(input_file)
    
    if not source_products:
        print("No products found in source file")
        return 0
    
    print(f"Found {len(source_products)} products in source file")
    
    filtered_products = filter_and_transform_products(source_products, start_key_number)
    
    if not filtered_products:
        print("No products match the filtering criteria")
        return 0
    
    print(f"Filtered {len(filtered_products)} products with 'ntb' category")
    
    print(f"Writing to: {output_file}")
    success = write_json_file(output_file, filtered_products)
    
    if success:
        print(f"Successfully wrote {len(filtered_products)} products to {output_file}")
        return len(filtered_products)
    else:
        print("Failed to write output file")
        return 0

def append_to_existing_json(input_file: str, output_file: str, start_key_number: int = 1) -> int:
    """
    Read from input file and append filtered products to existing output file
    
    Args:
        input_file: Path to input JSON file
        output_file: Path to output JSON file
        start_key_number: Starting number for new product keys
    
    Returns:
        Number of products added
    """
    existing_products = read_json_file(output_file)
    
    source_products = read_json_file(input_file)
    filtered_products = filter_and_transform_products(source_products, start_key_number)
    
    combined_products = existing_products + filtered_products
    success = write_json_file(output_file, combined_products)
    
    if success:
        print(f"Added {len(filtered_products)} products to {output_file}")
        print(f"Total products in output file: {len(combined_products)}")
        return len(filtered_products)
    else:
        return 0

if __name__ == "__main__":
    input_file = "retail_map.json"
    output_file = "joint_map.json"

    moved_count = process_json_files(input_file, output_file, start_key_number=1)

    
    if moved_count > 0:
        results = read_json_file(output_file)
        print(f"\n--- Results from {output_file} ---")
        for i, product in enumerate(results, 1):
            print(f"{i}. Product Key: {product['product_key']}")
            print(f"   Product Name: {product['product_name']}")
            print(f"   Category: {product['product_metadata']['product_category']}")
            print()
    
    print(f"\nTotal operations completed. Check {output_file} for final results.")