<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:ns="http://example.edu/ipt1"
    exclude-result-prefixes="ns">

    <xsl:output method="html" encoding="UTF-8" indent="yes"/>

    <xsl:template match="/ns:students">
        <html lang="en">
            <head>
                <meta charset="UTF-8"/>
                <title>Student Academic Report</title>
                <style>
                    body { 
                        font-family: Arial, sans-serif; 
                        margin: 30px; 
                        color: #222; 
                    }
                    h1 { 
                        margin-bottom: 16px; 
                    }
                    table { 
                        border-collapse: collapse; 
                        width: 100%; 
                        max-width: 720px; 
                    }
                    th, td { 
                        border: 1px solid #333; 
                        padding: 8px 12px; 
                        text-align: left; 
                    }
                    th { 
                        background-color: #efefef; 
                    }
                    p.summary { 
                        margin-top: 16px; 
                        font-weight: bold; 
                    }
                </style>
            </head>
            <body>
                <h1>Student Academic Report</h1>
                <table>
                    <thead>
                        <tr>
                            <th>Student ID</th>
                            <th>Student Name</th>
                            <th>Program</th>
                            <th>Grade</th>
                        </tr>
                    </thead>
                    <tbody>
                        <xsl:for-each select="ns:student">
                            <tr>
                                <td><xsl:value-of select="@id"/></td>
                                <td><xsl:value-of select="ns:name"/></td>
                                <td><xsl:value-of select="@program"/></td>
                                <td><xsl:value-of select="ns:grade"/></td>
                            </tr>
                        </xsl:for-each>
                    </tbody>
                </table>
                <p class="summary">
                    Total Student Records: <xsl:value-of select="count(ns:student)"/>
                </p>
            </body>
        </html>
    </xsl:template>
</xsl:stylesheet>