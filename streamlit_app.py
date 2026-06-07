<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kalkulator Kimia Digital</title>
    <!-- PWA Manifest -->
    <link rel="manifest" href="manifest.json">
    <meta name="theme-color" content="#1a5276">
    <meta name="apple-mobile-web-app-capable" content="yes">
    
    <style>
        :root {
            --primary: #1a5276;
            --secondary: #2874a6;
            --accent: #3498db;
            --success: #27ae60;
            --warning: #f39c12;
            --light: #ecf0f1;
            --dark: #2c3e50;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
            padding-bottom: 30px;
        }
        header {
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            color: white;
            padding: 20px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        header h1 { font-size: 24px; margin-bottom: 5px; }
        
        .container {
            max-width: 1100px;
            margin: 20px auto;
            padding: 0 15px;
        }
        
        /* Tab Navigation */
        .tabs {
            display: flex;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        .tab-btn {
            flex: 1;
            padding: 15px;
            border: none;
            background: white;
            cursor: pointer;
            font-size: 14px;
            font-weight: 700;
            color: #7f8c8d;
            transition: all 0.3s;
            border-bottom: 4px solid transparent;
        }
        .tab-btn:hover { background: #f8f9fa; }
        .tab-btn.active {
            color: var(--accent);
            border-bottom: 4px solid var(--accent);
            background: #f0f8ff;
        }
        
        /* Content Sections */
        .content-section {
            display: none;
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            animation: fadeIn 0.4s ease;
        }
        .content-section.active { display: block; }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(15px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .section-title {
            color: var(--primary);
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid var(--light);
            font-size: 20px;
        }
        
        /* Forms */
        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        @media (max-width: 600px) { .form-grid { grid-template-columns: 1fr; } }
        
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 6px; font-weight: 600; color: var(--dark); font-size: 14px;}
        input, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
        }
        input:focus, select:focus {
            outline: none;
            border-color: var(--accent);
        }
        
        button.calculate-btn {
            width: 100%;
            padding: 15px;
            background: var(--accent);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        /* Result Box */
        .result-box {
            margin-top: 20px;
            padding: 20px;
            background: #d5f5e3;
            border-left: 5px solid var(--success);
            border-radius: 8px;
            display: none;
        }
        .result-box.show { display: block; }
        .result-value { font-size: 24px; font-weight: bold; color: var(--success); }
        
        /* Periodic Table */
        .search-box { margin-bottom: 15px; }
        .table-container { overflow-x: auto; }
        
        table.periodic-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }
        table.periodic-table th, table.periodic-table td {
            padding: 10px 5px;
            border: 1px solid #ddd;
            text-align: center;
        }
        table.periodic-table th {
            background: var(--primary);
            color: white;
        }
        table.periodic-table tr:nth-child(even) { background: #f9f9f9; }
        
        /* Kategori warna unsur */
        .cat-alkali { background-color: #ffcccc; }
        .cat-alkaline { background-color: #fff2cc; }
        .cat-trans { background-color: #ffffcc; }
        .cat-nonmetal { background-color: #ccffcc; }
        
    </style>
</head>
<body>

<header>
    <h1>🧪 KALKULATOR KIMIA</h1>
    <p>Pembuatan Larutan • Pengenceran • Tabel Periodik</p>
</header>

<div class="container">
    
    <div class="tabs">
        <button class="tab-btn active" onclick="openTab('prep')">💧 Larutan</button>
        <button class="tab-btn" onclick="openTab('dilution')">💧 Pengenceran</button>
        <button class="tab-btn" onclick="openTab('table')">📘 Tabel Periodik</button>
    </div>

    <!-- 1. PEMBUATAN LARUTAN -->
    <div id="prep" class="content-section active">
        <h2 class="section-title">Pembuatan Larutan</h2>
        
        <div class="form-grid">
            <div class="form-group">
                <label>Pilih Zat Terlarut</label>
                <select id="chemicalSelect" onchange="updateMrDisplay()">
                    <option value="">-- Pilih Zat --</option>
                    <!-- Options akan diisi JS -->
                </select>
            </div>
            <div class="form-group">
                <label>Mr (Massa Molar)</label>
                <input type="text" id="currentMr" disabled style="background:#eee; color:#555;">
            </div>
            <div class="form-group">
                <label>Volume (mL)</label>
                <input type="number" id="volPrep" placeholder="500">
            </div>
            <div class="form-group">
                <label>Konsentrasi (M)</label>
                <input type="number" id="concPrep" placeholder="0.5">
            </div>
        </div>
        
        <button class="calculate-btn" onclick="calculateMass()">Hitung</button>
        
        <div class="result-box" id="resultPrep">
            <div class="result-label">Massa yang ditimbang:</div>
            <div class="result-value" id="valPrep">0 gram</div>
        </div>
    </div>

    <!-- 2. PENGENCERAN -->
    <div id="dilution" class="content-section">
        <h2 class="section-title">Pengenceran (C₁V₁ = C₂V₂)</h2>
        
        <div class="form-grid">
            <div class="form-group">
                <label>Konsentrasi Stok (M)</label>
                <input type="number" id="c1" placeholder="1.0">
            </div>
            <div class="form-group">
                <label>Konsentrasi Target (M)</label>
                <input type="number" id="c2" placeholder="0.1">
            </div>
            <div class="form-group">
                <label>Volume Target (mL)</label>
                <input type="number" id="v2" placeholder="100">
            </div>
        </div>
        
        <button class="calculate-btn" onclick="calculateDilution()">Hitung V₁</button>
        
        <div class="result-box" id="resultDil">
            <div class="result-label">Ambil Volume Stok (V₁):</div
