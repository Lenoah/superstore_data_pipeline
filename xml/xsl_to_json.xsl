<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
    <xsl:output method="text" encoding="UTF-8"/>
    <xsl:strip-space elements="*"/>
    
    <xsl:template match="/">{
  "orders": [<xsl:for-each select="//order">
    {
      "orderId": "<xsl:value-of select="normalize-space(@id)"/>",
      "orderDate": "<xsl:value-of select="normalize-space(order_date)"/>",
      "shipDate": "<xsl:value-of select="normalize-space(ship_date)"/>",
      "shipMode": "<xsl:value-of select="normalize-space(ship_mode)"/>",
      "customer": {
        "customerId": "<xsl:value-of select="normalize-space(customer/@id)"/>",
        "customerName": "<xsl:call-template name="escape-json"><xsl:with-param name="text" select="normalize-space(customer/name)"/></xsl:call-template>",
        "segment": "<xsl:value-of select="normalize-space(customer/segment)"/>",
        "address": {
          "country": "<xsl:value-of select="normalize-space(customer/address/country)"/>",
          "city": "<xsl:call-template name="escape-json"><xsl:with-param name="text" select="normalize-space(customer/address/city)"/></xsl:call-template>",
          "state": "<xsl:call-template name="escape-json"><xsl:with-param name="text" select="normalize-space(customer/address/state)"/></xsl:call-template>",
          "postalCode": "<xsl:value-of select="normalize-space(customer/address/postal_code)"/>",
          "region": "<xsl:value-of select="normalize-space(customer/address/region)"/>"
        }
      },
      "lines": [<xsl:for-each select="lines/line">
        {
          "rowId": <xsl:value-of select="@row_id"/>,
          "productId": "<xsl:value-of select="normalize-space(product_id)"/>",
          "productName": "<xsl:call-template name="escape-json"><xsl:with-param name="text" select="normalize-space(product_name)"/></xsl:call-template>",
          "category": "<xsl:value-of select="normalize-space(category)"/>",
          "subCategory": "<xsl:call-template name="escape-json"><xsl:with-param name="text" select="normalize-space(sub_category)"/></xsl:call-template>",
          "sales": <xsl:value-of select="normalize-space(sales)"/>,
          "quantity": <xsl:value-of select="normalize-space(quantity)"/>,
          "discount": <xsl:value-of select="normalize-space(discount)"/>,
          "profit": <xsl:value-of select="normalize-space(profit)"/>,
          "shipMode": "<xsl:value-of select="normalize-space(../../ship_mode)"/>",
          "shipDate": "<xsl:value-of select="normalize-space(../../ship_date)"/>"
        }<xsl:if test="position() != last()">,</xsl:if>
      </xsl:for-each>]
    }<xsl:if test="position() != last()">,</xsl:if>
  </xsl:for-each>]
}</xsl:template>
    
    <!-- Template pour échapper les caractères spéciaux JSON -->
    <xsl:template name="escape-json">
        <xsl:param name="text"/>
        <xsl:choose>
            <xsl:when test="contains($text, '\')">
                <xsl:value-of select="substring-before($text, '\')"/>\\<xsl:call-template name="escape-json"><xsl:with-param name="text" select="substring-after($text, '\')"/></xsl:call-template>
            </xsl:when>
            <xsl:when test="contains($text, '&quot;')">
                <xsl:value-of select="substring-before($text, '&quot;')"/>\&quot;<xsl:call-template name="escape-json"><xsl:with-param name="text" select="substring-after($text, '&quot;')"/></xsl:call-template>
            </xsl:when>
            <xsl:otherwise>
                <xsl:value-of select="$text"/>
            </xsl:otherwise>
        </xsl:choose>
    </xsl:template>
    
</xsl:stylesheet>