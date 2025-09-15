# Tienda Nube Price Updater

This tool allows you to update the prices of your products in a CSV file by a percentage you choose. The updated file will be saved in a separate folder, keeping your original data safe.

## How It Works
- Reads your product CSV file from the `data/input` folder.
- Asks you for the file name and the percentage to update prices.
- Updates the `Precio` column for all products.
- Saves the new file in the `data/output` folder with `-precios-actualizados` added to the name.

## Requirements
- Python 3 installed on your system.
- Your CSV file must be placed in the `data/input` folder.

## Step-by-Step Usage

1. **Place your CSV file**
   - Move your product CSV file to the `data/input` folder inside the project directory.
   - Example: `data/input/yourfile.csv`

2. **Run the script**
   - Open a terminal in the root of your project.
   - Run the following command:
     ```
     python price_update.py
     ```

3. **Follow the prompts**
   - Enter the name of your CSV file (e.g., `yourfile.csv`).
   - Enter the percentage to update prices (e.g., `10` for +10%, `-10` for -10%).

4. **Find your updated file**
   - The new file will be saved in the `data/output` folder.
   - The name will be like `yourfile-precios-actualizados.csv`.

## Folder Structure
```
project-root/
│
├── price_update.py
├── README.md
├── data/
│   ├── input/
│   │   └── yourfile.csv
│   └── output/
│       └── yourfile-precios-actualizados.csv
```

## Notes
- Only the `Precio` column is updated. All other data remains unchanged.
- The script supports CSV files encoded in UTF-8 or Latin-1.
- Error messages and prompts are in Spanish for user clarity.

## Troubleshooting
- If you see an error about missing files, make sure your CSV is in the `data/input` folder.
- If you see encoding errors, check that your CSV is saved in UTF-8 or Latin-1.

---
For any questions or improvements, feel free to contact the developer.
