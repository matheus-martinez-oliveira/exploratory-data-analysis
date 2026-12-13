import unittest
import pandas as pd
from analysis import clean, summarize

class AnalysisTests(unittest.TestCase):
    def test_sales_and_cancellations(self):
        raw = pd.DataFrame([
            ["1","A","Item",2,"2011-01-01",3,10,"UK"],
            ["1","B","Item",1,"2011-01-01",4,None,"UK"],
            ["C2","A","Item",-2,"2011-01-02",3,10,"UK"],
            ["3","A","Item",1,"2011-01-02",0,10,"UK"]
        ], columns=["InvoiceNo","StockCode","Description","Quantity","InvoiceDate","UnitPrice","CustomerID","Country"])
        sales, quality = clean(raw)
        self.assertEqual(quality["excluded_rows"], 2)
        self.assertEqual(summarize(sales), {"gross_sales_gbp":10.0,"orders":1,"known_customers":1,"average_order_value_gbp":10.0,"units":3})
    def test_missing_columns(self):
        with self.assertRaises(ValueError):
            clean(pd.DataFrame())
