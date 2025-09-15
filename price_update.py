
import csv
import os

INPUT_DIR = 'data/input'
OUTPUT_DIR = 'data/output'

def print_banner():
    print('\n' + '='*60)
    print('🛒  ACTUALIZADOR DE PRECIOS TIENDA NUBE  🛒')
    print('='*60 + '\n')

def print_error(msg):
    print('\n' + '='*60)
    print(f'❌ ERROR: {msg}')
    print('='*60 + '\n')

def print_success(output_path):
    print('\n' + '='*60)
    print('✅ ¡PROCESO COMPLETADO CON ÉXITO! ✅')
    print('El archivo actualizado se guardó en:')
    print(f'👉 {output_path}')
    print('='*60 + '\n')

def get_file_paths():
    file_name = input('📄 Ingrese el nombre del archivo CSV (ej: archivo.csv):\n👉 ')
    input_path = os.path.join(INPUT_DIR, file_name)
    if not os.path.isfile(input_path):
        print_error(f'No se encontró el archivo: {input_path}')
        return None, None
    output_name = file_name.replace('.csv', '-precios-actualizados.csv')
    output_path = os.path.join(OUTPUT_DIR, output_name)
    return input_path, output_path

def get_percentage():
    try:
        percentage = float(input('\n💲 Ingrese el porcentaje de actualización de precios (ej: 10 para +10%, -10 para -10%):\n👉 '))
        return percentage
    except ValueError:
        print_error('Porcentaje inválido.')
        return None

def update_prices_csv(input_path, output_path, percentage):
    """
    Reads a CSV file, updates the 'Precio' column by the given percentage, and saves the result.
    """
    try:
        with open(input_path, encoding='utf-8') as infile:
            reader = csv.reader(infile, delimiter=';')
            rows = list(reader)
    except UnicodeDecodeError:
        with open(input_path, encoding='latin-1') as infile:
            reader = csv.reader(infile, delimiter=';')
            rows = list(reader)

    header = rows[0]
    try:
        idx_precio = header.index('Precio')
    except ValueError:
        print_error('No se encontró la columna "Precio".')
        return False

    for row in rows[1:]:
        original_price = row[idx_precio]
        price_str = original_price.replace(',', '')
        try:
            price = float(price_str)
            new_price = price * (1 + percentage / 100)
            row[idx_precio] = '{:,.2f}'.format(new_price)
        except ValueError:
            pass

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8', newline='') as outfile:
        writer = csv.writer(outfile, delimiter=';')
        writer.writerows(rows)
    return True

def main():
    print_banner()
    input_path, output_path = get_file_paths()
    if not input_path:
        return
    percentage = get_percentage()
    if percentage is None:
        return
    success = update_prices_csv(input_path, output_path, percentage)
    if success:
        print_success(output_path)

if __name__ == '__main__':
    main()
