<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
    <xsl:output method="html" encoding="UTF-8" indent="yes"/>
    
    <!-- Template principal -->
    <xsl:template match="/">
        <html>
        <head>
            <meta charset="UTF-8"/>
            <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
            <title>Superstore - Dashboard Analytique</title>
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    padding: 20px;
                    color: #333;
                }
                
                .container {
                    max-width: 1400px;
                    margin: 0 auto;
                    background: white;
                    border-radius: 20px;
                    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                    overflow: hidden;
                }
                
                header {
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 40px;
                    text-align: center;
                }
                
                header h1 {
                    font-size: 2.5em;
                    margin-bottom: 10px;
                    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
                }
                
                header p {
                    font-size: 1.1em;
                    opacity: 0.9;
                }
                
                .content {
                    padding: 40px;
                }
                
                .kpi-grid {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 20px;
                    margin-bottom: 40px;
                }
                
                .kpi-card {
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
                    transition: transform 0.3s ease;
                }
                
                .kpi-card:hover {
                    transform: translateY(-5px);
                }
                
                .kpi-card.green {
                    background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
                }
                
                .kpi-card.orange {
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                }
                
                .kpi-card.blue {
                    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
                }
                
                .kpi-label {
                    font-size: 0.9em;
                    opacity: 0.9;
                    margin-bottom: 10px;
                    text-transform: uppercase;
                    letter-spacing: 1px;
                }
                
                .kpi-value {
                    font-size: 2.5em;
                    font-weight: bold;
                }
                
                .section {
                    margin-bottom: 50px;
                }
                
                .section-title {
                    font-size: 1.8em;
                    color: #667eea;
                    margin-bottom: 20px;
                    padding-bottom: 10px;
                    border-bottom: 3px solid #667eea;
                }
                
                table {
                    width: 100%;
                    border-collapse: collapse;
                    background: white;
                    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                    border-radius: 10px;
                    overflow: hidden;
                }
                
                thead {
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                }
                
                th {
                    padding: 15px;
                    text-align: left;
                    font-weight: 600;
                    text-transform: uppercase;
                    font-size: 0.85em;
                    letter-spacing: 0.5px;
                }
                
                td {
                    padding: 15px;
                    border-bottom: 1px solid #f0f0f0;
                }
                
                tbody tr:hover {
                    background-color: #f8f9ff;
                }
                
                .positive { color: #11998e; font-weight: bold; }
                .negative { color: #f5576c; font-weight: bold; }
                .rank { 
                    background: #667eea;
                    color: white;
                    padding: 5px 10px;
                    border-radius: 50%;
                    font-weight: bold;
                    display: inline-block;
                    min-width: 30px;
                    text-align: center;
                }
                
                .alert-box {
                    background: #fff3cd;
                    border-left: 5px solid #ffc107;
                    padding: 20px;
                    margin-bottom: 20px;
                    border-radius: 5px;
                }
                
                .alert-box.danger {
                    background: #f8d7da;
                    border-left-color: #dc3545;
                }
                
                .badge {
                    display: inline-block;
                    padding: 5px 10px;
                    border-radius: 20px;
                    font-size: 0.85em;
                    font-weight: bold;
                }
                
                .badge.consumer { background: #e3f2fd; color: #1976d2; }
                .badge.corporate { background: #f3e5f5; color: #7b1fa2; }
                .badge.home-office { background: #e8f5e9; color: #388e3c; }
            </style>
        </head>
        <body>
            <div class="container">
                <!-- Header -->
                <header>
                    <h1>📊 SUPERSTORE ANALYTICS DASHBOARD</h1>
                    <p>Business Intelligence Report - Performance Overview</p>
                </header>
                
                <div class="content">
                    <!-- KPIs Globaux -->
                    <div class="kpi-grid">
                        <div class="kpi-card">
                            <div class="kpi-label">💰 Total Ventes</div>
                            <div class="kpi-value">
                                $<xsl:value-of select="format-number(sum(//line/sales), '#,##0.00')"/>
                            </div>
                        </div>
                        
                        <div class="kpi-card green">
                            <div class="kpi-label">📈 Total Profit</div>
                            <div class="kpi-value">
                                $<xsl:value-of select="format-number(sum(//line/profit), '#,##0.00')"/>
                            </div>
                        </div>
                        
                        <div class="kpi-card orange">
                            <div class="kpi-label">📦 Commandes</div>
                            <div class="kpi-value">
                                <xsl:value-of select="count(//order)"/>
                            </div>
                        </div>
                        
                        <div class="kpi-card blue">
                            <div class="kpi-label">📊 Marge Moyenne</div>
                            <div class="kpi-value">
                                <xsl:value-of select="format-number((sum(//line/profit) div sum(//line/sales)) * 100, '0.00')"/>%
                            </div>
                        </div>
                    </div>
                    
                    <!-- Top 10 Produits -->
                    <div class="section">
                        <h2 class="section-title">🏆 Top 10 Produits les Plus Rentables</h2>
                        <table>
                            <thead>
                                <tr>
                                    <th>#</th>
                                    <th>Produit</th>
                                    <th>Catégorie</th>
                                    <th>Ventes</th>
                                    <th>Profit</th>
                                    <th>Marge</th>
                                </tr>
                            </thead>
                            <tbody>
                                <xsl:for-each select="//line">
                                    <xsl:sort select="profit" data-type="number" order="descending"/>
                                    <xsl:if test="position() &lt;= 10">
                                        <tr>
                                            <td><span class="rank"><xsl:value-of select="position()"/></span></td>
                                            <td><xsl:value-of select="product_name"/></td>
                                            <td><xsl:value-of select="sub_category"/></td>
                                            <td>$<xsl:value-of select="format-number(sales, '#,##0.00')"/></td>
                                            <td class="positive">$<xsl:value-of select="format-number(profit, '#,##0.00')"/></td>
                                            <td><xsl:value-of select="format-number((profit div sales) * 100, '0.0')"/>%</td>
                                        </tr>
                                    </xsl:if>
                                </xsl:for-each>
                            </tbody>
                        </table>
                    </div>
                    
                    <!-- Produits à Éviter -->
                    <div class="section">
                        <div class="alert-box danger">
                            <strong>⚠️ ALERTE :</strong> Les produits ci-dessous génèrent des pertes et devraient être évités !
                        </div>
                        <h2 class="section-title">❌ Top 10 Produits Non Rentables (À ÉVITER)</h2>
                        <table>
                            <thead>
                                <tr>
                                    <th>#</th>
                                    <th>Produit</th>
                                    <th>Catégorie</th>
                                    <th>Ventes</th>
                                    <th>Perte</th>
                                </tr>
                            </thead>
                            <tbody>
                                <xsl:for-each select="//line[profit &lt; 0]">
                                    <xsl:sort select="profit" data-type="number" order="ascending"/>
                                    <xsl:if test="position() &lt;= 10">
                                        <tr>
                                            <td><xsl:value-of select="position()"/></td>
                                            <td><xsl:value-of select="product_name"/></td>
                                            <td><xsl:value-of select="sub_category"/></td>
                                            <td>$<xsl:value-of select="format-number(sales, '#,##0.00')"/></td>
                                            <td class="negative">$<xsl:value-of select="format-number(profit, '#,##0.00')"/></td>
                                        </tr>
                                    </xsl:if>
                                </xsl:for-each>
                            </tbody>
                        </table>
                    </div>
                    
                    <!-- Analyse par Région -->
                    <div class="section">
                        <h2 class="section-title">🌍 Performance par Région</h2>
                        <table>
                            <thead>
                                <tr>
                                    <th>Région</th>
                                    <th>Ventes</th>
                                    <th>Profit</th>
                                    <th>Nb Commandes</th>
                                    <th>Marge</th>
                                </tr>
                            </thead>
                            <tbody>
                                <!-- West -->
                                <tr>
                                    <td><strong>West</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/address/region='West']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/address/region='West']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/address/region='West'])"/></td>
                                    <td>
                                        <xsl:variable name="west_sales" select="sum(//order[customer/address/region='West']//line/sales)"/>
                                        <xsl:variable name="west_profit" select="sum(//order[customer/address/region='West']//line/profit)"/>
                                        <xsl:value-of select="format-number(($west_profit div $west_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                                <!-- East -->
                                <tr>
                                    <td><strong>East</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/address/region='East']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/address/region='East']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/address/region='East'])"/></td>
                                    <td>
                                        <xsl:variable name="east_sales" select="sum(//order[customer/address/region='East']//line/sales)"/>
                                        <xsl:variable name="east_profit" select="sum(//order[customer/address/region='East']//line/profit)"/>
                                        <xsl:value-of select="format-number(($east_profit div $east_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                                <!-- Central -->
                                <tr>
                                    <td><strong>Central</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/address/region='Central']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/address/region='Central']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/address/region='Central'])"/></td>
                                    <td>
                                        <xsl:variable name="central_sales" select="sum(//order[customer/address/region='Central']//line/sales)"/>
                                        <xsl:variable name="central_profit" select="sum(//order[customer/address/region='Central']//line/profit)"/>
                                        <xsl:value-of select="format-number(($central_profit div $central_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                                <!-- South -->
                                <tr>
                                    <td><strong>South</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/address/region='South']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/address/region='South']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/address/region='South'])"/></td>
                                    <td>
                                        <xsl:variable name="south_sales" select="sum(//order[customer/address/region='South']//line/sales)"/>
                                        <xsl:variable name="south_profit" select="sum(//order[customer/address/region='South']//line/profit)"/>
                                        <xsl:value-of select="format-number(($south_profit div $south_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    
                    <!-- Analyse par Segment Client -->
                    <div class="section">
                        <h2 class="section-title">👥 Performance par Segment Client</h2>
                        <table>
                            <thead>
                                <tr>
                                    <th>Segment</th>
                                    <th>Ventes</th>
                                    <th>Profit</th>
                                    <th>Nb Clients</th>
                                    <th>Valeur Moy/Client</th>
                                </tr>
                            </thead>
                            <tbody>
                                <!-- Consumer -->
                                <tr>
                                    <td><span class="badge consumer">Consumer</span></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/segment='Consumer']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/segment='Consumer']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/segment='Consumer'])"/></td>
                                    <td>
                                        $<xsl:value-of select="format-number(sum(//order[customer/segment='Consumer']//line/sales) div count(//order[customer/segment='Consumer']), '#,##0.00')"/>
                                    </td>
                                </tr>
                                <!-- Corporate -->
                                <tr>
                                    <td><span class="badge corporate">Corporate</span></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/segment='Corporate']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/segment='Corporate']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/segment='Corporate'])"/></td>
                                    <td>
                                        $<xsl:value-of select="format-number(sum(//order[customer/segment='Corporate']//line/sales) div count(//order[customer/segment='Corporate']), '#,##0.00')"/>
                                    </td>
                                </tr>
                                <!-- Home Office -->
                                <tr>
                                    <td><span class="badge home-office">Home Office</span></td>
                                    <td>$<xsl:value-of select="format-number(sum(//order[customer/segment='Home Office']//line/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//order[customer/segment='Home Office']//line/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//order[customer/segment='Home Office'])"/></td>
                                    <td>
                                        $<xsl:value-of select="format-number(sum(//order[customer/segment='Home Office']//line/sales) div count(//order[customer/segment='Home Office']), '#,##0.00')"/>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    
                    <!-- Analyse par Catégorie -->
                    <div class="section">
                        <h2 class="section-title">📦 Performance par Catégorie</h2>
                        <table>
                            <thead>
                                <tr>
                                    <th>Catégorie</th>
                                    <th>Ventes</th>
                                    <th>Profit</th>
                                    <th>Nb Produits Vendus</th>
                                    <th>Marge</th>
                                </tr>
                            </thead>
                            <tbody>
                                <!-- Technology -->
                                <tr>
                                    <td><strong>📱 Technology</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//line[category='Technology']/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//line[category='Technology']/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//line[category='Technology'])"/></td>
                                    <td>
                                        <xsl:variable name="tech_sales" select="sum(//line[category='Technology']/sales)"/>
                                        <xsl:variable name="tech_profit" select="sum(//line[category='Technology']/profit)"/>
                                        <xsl:value-of select="format-number(($tech_profit div $tech_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                                <!-- Furniture -->
                                <tr>
                                    <td><strong>🪑 Furniture</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//line[category='Furniture']/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//line[category='Furniture']/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//line[category='Furniture'])"/></td>
                                    <td>
                                        <xsl:variable name="furn_sales" select="sum(//line[category='Furniture']/sales)"/>
                                        <xsl:variable name="furn_profit" select="sum(//line[category='Furniture']/profit)"/>
                                        <xsl:value-of select="format-number(($furn_profit div $furn_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                                <!-- Office Supplies -->
                                <tr>
                                    <td><strong>📎 Office Supplies</strong></td>
                                    <td>$<xsl:value-of select="format-number(sum(//line[category='Office Supplies']/sales), '#,##0.00')"/></td>
                                    <td class="positive">$<xsl:value-of select="format-number(sum(//line[category='Office Supplies']/profit), '#,##0.00')"/></td>
                                    <td><xsl:value-of select="count(//line[category='Office Supplies'])"/></td>
                                    <td>
                                        <xsl:variable name="office_sales" select="sum(//line[category='Office Supplies']/sales)"/>
                                        <xsl:variable name="office_profit" select="sum(//line[category='Office Supplies']/profit)"/>
                                        <xsl:value-of select="format-number(($office_profit div $office_sales) * 100, '0.00')"/>%
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                    
                </div>
            </div>
        </body>
        </html>
    </xsl:template>
    
</xsl:stylesheet>