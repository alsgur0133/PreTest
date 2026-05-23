# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "Assets" / "Scripts"

def u(*codes):
    return "".join(chr(c) for c in codes)

# Korean text
R_START = u(0xC2DC, 0xC791)
R_VM_INIT = u(0xC790, 0xD310, 0xAE30, 0x20, 0xCD08, 0xAE30, 0xD654)
R_MONEY = u(0xC7AC, 0xD654, 0x20, 0xD68D, 0xB4DD)
R_PURCHASE = u(0xC0C1, 0xD488, 0x20, 0xAD6C, 0xB9E4)
R_INVENTORY = u(0xC778, 0xBCA4, 0xD1A0, 0xB9AC)
R_UI = u(0x55, 0x49, 0x20, 0xAC31, 0xC2E0)
R_LOG = u(0xB85C, 0xADF8)
R_JSON_LOAD = u(0x4A, 0x53, 0x4F, 0x4E, 0x20, 0xB85C, 0xB4DC)
R_JSON_UTIL = u(0x4A, 0x53, 0x4F, 0x4E, 0x20, 0xC720, 0xD2B8)
R_DATA_CLASS = u(0xB370, 0xC774, 0xD130, 0x20, 0xD074, 0xB798, 0xC2A4)
R_DATA_SET = u(0xB370, 0xC774, 0xD130, 0x20, 0xC124, 0xC815)
R_BTN = u(0xBC84, 0xD2BC)
R_PARSE = u(0xD30C, 0xC2F1)
R_FORMAT = u(0xD3EC, 0xB97C, 0xD7A5)

MSG = {
    "data_null": "DataParsing" + u(0xC774, 0x20) + u(0xC5F0, 0xACB0, 0xB418, 0xC9C0, 0x20) + u(0xC54A, 0xC558, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "init": u(0xC790, 0xD310, 0xAE30, 0x20, 0xCD08, 0xAE30, 0xD654, 0x20, 0xC644, 0xB8CC, 0x20, 0x28, 0x49, 0x44, 0x3A, 0x20),
    "init_status": u(0x2C, 0x20, 0xC0C1, 0xD0DC, 0x3A, 0x20),
    "inactive_init": u(0xC790, 0xD310, 0xAE30, 0xAC00, 0x20, 0x49, 0x6E, 0x61, 0x63, 0x74, 0x69, 0x76, 0x65, 0x20, 0xC0C1, 0xD0DC, 0xC785, 0xB2C8, 0xB2E4, 0x2E, 0x20) + u(0xAD6C, 0xB9E4, 0x20, 0xBC0F, 0x20, 0xC7AC, 0xD654, 0x20, 0xD68D, 0xB4DD, 0xC774, 0x20, 0xC81C, 0xD55C, 0xB429, 0xB2C8, 0xB2E4) + ".",
    "product_ref": u(0xC0C1, 0xD488, 0x20, 0xBAA9, 0xB85D, 0x20, 0xCD08, 0xAE30, 0xD654, 0xC5D0, 0x20, 0xD544, 0xC694, 0xD55C, 0x20, 0xCC38, 0xC870, 0xAC00, 0x20, 0xC5F0, 0xACB0, 0xB418, 0xC9C0, 0x20, 0xC54A, 0xC558, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "product_empty": u(0xC0C1, 0xD488, 0x20, 0xB370, 0xC774, 0xD130, 0xAC00, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "product_ui_null": u(0xC0C1, 0xD488, 0x20, 0xD504, 0xB9AC, 0xD339, 0xC5D0, 0x20, 0x50, 0x72, 0x6F, 0x64, 0x75, 0x63, 0x74, 0x49, 0x74, 0x65, 0x6D, 0x55, 0x49, 0xAC00, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "action_money": u(0xC7AC, 0xD654, 0x20, 0xD68D, 0xB4DD),
    "money_fail": u(0xC7AC, 0xD654, 0x20, 0xD68D, 0xB4DD, 0x20, 0xC2E4, 0xD328, 0x3A, 0x20, 0xCD5C, 0xB300, 0x20, 0xBCF4, 0xC720, 0x20, 0xAE08, 0xC561, 0xC740, 0x20),
    "won_suffix": u(0xC6D0, 0xC785, 0xB2C8, 0xB2E4) + ".",
    "money_ok": u(0xC7AC, 0xD654, 0x20, 0xD68D, 0xB4DD, 0x3A, 0x20, 0x2B),
    "won_div": u(0xC6D0, 0x20, 0x2F, 0x20),
    "action_purchase": u(0xC0C1, 0xD488, 0x20, 0xAD6C, 0xB9E4),
    "fail_stock": u(0xAD6C, 0xB9E4, 0x20, 0xC2E4, 0xD328, 0x3A, 0x20, 0x27),
    "stock_suffix": u(0x27, 0x20, 0xC7AC, 0xACE0, 0x20, 0xBD80, 0xC871),
    "fail_money": u(0xAD6C, 0xB9E4, 0x20, 0xC2E4, 0xD328, 0x3A, 0x20, 0x27),
    "money_need": u(0x27, 0x20, 0xC794, 0xC561, 0x20, 0xBD80, 0xC871, 0x20, 0x28, 0xD544, 0xC694, 0x3A, 0x20),
    "purchase_ok": u(0xC0C1, 0xD488, 0x20, 0xAD6C, 0xB9E4, 0x3A, 0x20, 0x27),
    "beverage_null": u(0x42, 0x65, 0x76, 0x65, 0x72, 0x61, 0x67, 0x65, 0x20, 0xD504, 0xB9AC, 0xD339, 0xC5D0, 0x20, 0x42, 0x65, 0x76, 0x65, 0x72, 0x61, 0x67, 0x65, 0x49, 0x74, 0x65, 0x6D, 0x55, 0x49, 0xAC00, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "action_consume": u(0xC74C, 0xB8CC, 0x20, 0xC18C, 0xBE44),
    "consume": u(0xC74C, 0xB8CC, 0x20, 0xC18C, 0xBE44, 0x3A, 0x20, 0x27),
    "inactive_status": u(0xC0C1, 0xD0DC, 0x3A, 0x20, 0x27),
    "inactive_suffix": u(0x27, 0x20, 0xC791, 0xC5C5, 0xC774, 0x20, 0xCDE8, 0xC18C, 0xB418, 0xC5C8, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
    "product_image": u(0xC0C1, 0xD488, 0x20, 0xC774, 0xBBF8, 0xC9C0, 0xB97C, 0x20, 0xCC3E, 0xC744, 0x20, 0xC218, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4, 0x3A, 0x20),
    "inventory_image": u(0xC778, 0xBCA4, 0xD1A0, 0xB9AC, 0x20, 0xC774, 0xBBF8, 0xC9C0, 0xB97C, 0x20, 0xCC3E, 0xC744, 0x20, 0xC218, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4, 0x3A, 0x20),
    "json_not_found": u(0x49, 0x74, 0x65, 0x6D, 0x73, 0x2E, 0x6A, 0x73, 0x6F, 0x6E, 0x20, 0xD30C, 0xC77C, 0xC744, 0x20, 0xCC3E, 0xC744, 0x20, 0xC218, 0x20, 0xC5C6, 0xC2B5, 0xB2C8, 0xB2E4, 0x2E, 0x20, 0xACBD, 0xB85C, 0x3A, 0x20, 0x41, 0x73, 0x73, 0x65, 0x74, 0x73, 0x2F, 0x52, 0x65, 0x73, 0x6F, 0x75, 0x72, 0x63, 0x65, 0x73, 0x2F, 0x49, 0x74, 0x65, 0x6D, 0x73, 0x2E, 0x6A, 0x73, 0x6F, 0x6E),
    "json_parse_fail": u(0x49, 0x74, 0x65, 0x6D, 0x73, 0x2E, 0x6A, 0x73, 0x6F, 0x6E, 0x20, 0xD30C, 0xC2F1, 0xC5D0, 0x20, 0xC2E4, 0xD328, 0xD588, 0xC2B5, 0xB2C8, 0xB2E4) + ".",
}

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8-sig", newline="\n")

write(ROOT / "Data" / "DataParsing.cs", f'''using System;
using UnityEngine;

public class DataParsing : MonoBehaviour
{{
    string machineId;
    string status;
    ProductData[] products;

    public string MachineId => machineId;
    public string Status => status;
    public ProductData[] Products => products;

    public bool IsActive =>
        string.Equals(status, "active", StringComparison.OrdinalIgnoreCase);

    #region {R_START}
    void Awake()
    {{
        LoadItemsJson();
    }}
    #endregion

    #region {R_JSON_LOAD}
    void LoadItemsJson()
    {{
        TextAsset jsonFile = Resources.Load<TextAsset>("Items");

        if (jsonFile == null)
        {{
            Debug.LogError("{MSG["json_not_found"]}");
            return;
        }}

        string json = jsonFile.text;
        if (!string.IsNullOrEmpty(json) && json[0] == '\\uFEFF')
        {{
            json = json.Substring(1);
        }}

        ItemsJsonRoot data = JsonUtility.FromJson<ItemsJsonRoot>(json);
        if (data == null)
        {{
            Debug.LogError("{MSG["json_parse_fail"]}");
            return;
        }}

        machineId = data.machineId;
        status = data.status;

        if (string.IsNullOrEmpty(machineId))
        {{
            machineId = JsonFieldReader.ReadString(json, "machineId");
        }}

        if (string.IsNullOrEmpty(machineId))
        {{
            machineId = JsonFieldReader.ReadString(json, "machineid");
        }}

        if (string.IsNullOrEmpty(status))
        {{
            status = JsonFieldReader.ReadString(json, "status");
        }}

        if (data.products == null || data.products.Length == 0)
        {{
            products = Array.Empty<ProductData>();
            return;
        }}

        products = new ProductData[data.products.Length];
        for (int i = 0; i < data.products.Length; i++)
        {{
            ProductJson source = data.products[i];
            products[i] = new ProductData
            {{
                name = source.name,
                price = source.price.ToString("N0") + " Won",
                count = source.stock.ToString() + " ea",
                image = source.name
            }};
        }}
    }}
    #endregion
}}

#region {R_JSON_UTIL}
public static class JsonFieldReader
{{
    public static string ReadString(string json, string fieldName)
    {{
        if (string.IsNullOrEmpty(json) || string.IsNullOrEmpty(fieldName))
        {{
            return string.Empty;
        }}

        string key = "\\"" + fieldName + "\\"";
        int keyIndex = json.IndexOf(key, StringComparison.Ordinal);
        if (keyIndex < 0)
        {{
            return string.Empty;
        }}

        int colonIndex = json.IndexOf(':', keyIndex + key.Length);
        if (colonIndex < 0)
        {{
            return string.Empty;
        }}

        int firstQuote = json.IndexOf('"', colonIndex + 1);
        if (firstQuote < 0)
        {{
            return string.Empty;
        }}

        int secondQuote = json.IndexOf('"', firstQuote + 1);
        if (secondQuote < 0)
        {{
            return string.Empty;
        }}

        return json.Substring(firstQuote + 1, secondQuote - firstQuote - 1);
    }}
}}
#endregion

#region {R_DATA_CLASS}
[Serializable]
public class ItemsJsonRoot
{{
    public string machineId;
    public string status;
    public ProductJson[] products;
}}

[Serializable]
public class ProductJson
{{
    public int id;
    public string name;
    public int price;
    public int stock;
    public string type;
    public string imageUrl;
}}

[Serializable]
public class ProductData
{{
    public string name;
    public string price;
    public string count;
    public string image;
}}
#endregion
''')

write(ROOT / "UI" / "VendingMachineManager.cs", f'''using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class VendingMachineManager : MonoBehaviour
{{
    public static VendingMachineManager Me;

    public DataParsing dataParsing;

    public TextMeshProUGUI txtId;
    public Image imgPowerLight;

    public Transform productContent;
    public GameObject productItemPrefab;

    public TextMeshProUGUI txtCurrentMoney;
    public Button btnEarn100;
    public Button btnEarn1000;
    public int maxMoney = 10000;

    public Transform inventoryContent;
    public GameObject beveragePrefab;

    public Transform logContent;
    public TextMeshProUGUI logEntryPrefab;
    public ScrollRect scrollLog;

    int currentMoney;
    bool activeCh;
    bool logScrollCh;

    #region {R_START}
    void Awake()
    {{
        Me = this;
    }}

    public void Start()
    {{
        if (scrollLog == null && logContent != null)
        {{
            scrollLog = logContent.GetComponentInParent<ScrollRect>();
        }}

        if (btnEarn100 != null)
        {{
            btnEarn100.onClick.AddListener(OnClickEarn100Btn);
        }}

        if (btnEarn1000 != null)
        {{
            btnEarn1000.onClick.AddListener(OnClickEarn1000Btn);
        }}

        InitMachine();
        CreateProductItems();
        RefreshMoneyUI();
    }}
    #endregion

    #region {R_VM_INIT}
    void InitMachine()
    {{
        if (dataParsing == null)
        {{
            Debug.LogError("{MSG["data_null"]}");
            return;
        }}

        activeCh = dataParsing.IsActive;

        if (txtId != null)
        {{
            txtId.text = dataParsing.MachineId;
        }}

        if (imgPowerLight != null)
        {{
            imgPowerLight.color = activeCh
                ? new Color32(0, 255, 0, 255)
                : new Color32(255, 0, 0, 255);
        }}

        WriteLog("{MSG["init"]}" + dataParsing.MachineId + "{MSG["init_status"]}" + dataParsing.Status + ")");

        if (!activeCh)
        {{
            WriteLog("{MSG["inactive_init"]}");
        }}
    }}

    void CreateProductItems()
    {{
        if (dataParsing == null || productContent == null || productItemPrefab == null)
        {{
            Debug.LogError("{MSG["product_ref"]}");
            return;
        }}

        ProductData[] productList = dataParsing.Products;
        if (productList == null)
        {{
            Debug.LogError("{MSG["product_empty"]}");
            return;
        }}

        foreach (ProductData product in productList)
        {{
            GameObject itemObj = Instantiate(productItemPrefab, productContent);
            ProductItemUI itemUI = itemObj.GetComponent<ProductItemUI>();

            if (itemUI == null)
            {{
                Debug.LogError("{MSG["product_ui_null"]}");
                continue;
            }}

            itemUI.SetData(product);
        }}
    }}
    #endregion

    #region {R_MONEY}
    public void OnClickEarn100Btn()
    {{
        AddMoney(100);
    }}

    public void OnClickEarn1000Btn()
    {{
        AddMoney(1000);
    }}

    public void AddMoney(int amount)
    {{
        if (IsInactive("{MSG["action_money"]}"))
        {{
            return;
        }}

        int beforeMoney = currentMoney;
        currentMoney = Mathf.Min(currentMoney + amount, maxMoney);
        RefreshMoneyUI();

        if (beforeMoney == currentMoney)
        {{
            WriteLog("{MSG["money_fail"]}" + maxMoney.ToString("N0") + "{MSG["won_suffix"]}");
            return;
        }}

        WriteLog("{MSG["money_ok"]}" + amount.ToString("N0") + "{MSG["won_div"]}" + MoneyUtil.ToMoneyString(currentMoney));
    }}
    #endregion

    #region {R_PURCHASE}
    public void PurchaseProduct(ProductData product, ProductItemUI itemUI)
    {{
        if (IsInactive("{MSG["action_purchase"]}"))
        {{
            return;
        }}

        int price = MoneyUtil.ParseNumber(product.price);
        int count = MoneyUtil.ParseNumber(product.count);

        if (count <= 0)
        {{
            WriteLog("{MSG["fail_stock"]}" + product.name + "{MSG["stock_suffix"]}");
            return;
        }}

        if (currentMoney < price)
        {{
            WriteLog("{MSG["fail_money"]}" + product.name + "{MSG["money_need"]}" + product.price + ")");
            return;
        }}

        currentMoney -= price;
        RefreshMoneyUI();

        count--;
        product.count = MoneyUtil.ToCountString(count);
        itemUI.Refresh(product);
        AddInventoryItem(product);

        WriteLog("{MSG["purchase_ok"]}" + product.name + "' / " + MoneyUtil.ToMoneyString(currentMoney));
    }}
    #endregion

    #region {R_INVENTORY}
    void AddInventoryItem(ProductData product)
    {{
        GameObject beverageObj = Instantiate(beveragePrefab, inventoryContent);
        BeverageItemUI beverageUI = beverageObj.GetComponent<BeverageItemUI>();

        if (beverageUI == null)
        {{
            Debug.LogError("{MSG["beverage_null"]}");
            return;
        }}

        beverageUI.SetData(product);
    }}

    public void ConsumeProduct(BeverageItemUI beverageItem)
    {{
        if (IsInactive("{MSG["action_consume"]}"))
        {{
            return;
        }}

        WriteLog("{MSG["consume"]}" + beverageItem.ProductName + "'");
        beverageItem.gameObject.SetActive(false);
    }}
    #endregion

    #region {R_UI}
    void RefreshMoneyUI()
    {{
        if (txtCurrentMoney != null)
        {{
            txtCurrentMoney.text = MoneyUtil.ToMoneyString(currentMoney);
        }}
    }}

    bool IsInactive(string actionName)
    {{
        if (activeCh)
        {{
            return false;
        }}

        WriteLog("Inactive {MSG["inactive_status"]}" + actionName + "{MSG["inactive_suffix"]}");
        return true;
    }}
    #endregion

    #region {R_LOG}
    void WriteLog(string message)
    {{
        if (logContent == null || logEntryPrefab == null)
        {{
            Debug.Log("[LOG] " + message);
            return;
        }}

        TextMeshProUGUI entry = Instantiate(logEntryPrefab, logContent);
        entry.text = message;
        entry.gameObject.SetActive(true);

        if (!logScrollCh)
        {{
            logScrollCh = true;
            StartCoroutine(ScrollLogToBottomNextFrame());
        }}
    }}

    IEnumerator ScrollLogToBottomNextFrame()
    {{
        yield return null;

        if (scrollLog == null && logContent != null)
        {{
            scrollLog = logContent.GetComponentInParent<ScrollRect>();
        }}

        if (logContent is RectTransform contentRect)
        {{
            LayoutRebuilder.ForceRebuildLayoutImmediate(contentRect);
        }}

        Canvas.ForceUpdateCanvases();

        if (scrollLog != null)
        {{
            scrollLog.verticalNormalizedPosition = 0f;
        }}

        logScrollCh = false;
    }}
    #endregion
}}
''')

write(ROOT / "UI" / "ProductItemUI.cs", f'''using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ProductItemUI : MonoBehaviour
{{
    public TextMeshProUGUI nameText;
    public TextMeshProUGUI priceText;
    public TextMeshProUGUI countText;
    public Image productImage;
    public Button button;

    ProductData productData;

    #region {R_DATA_SET}
    public void SetData(ProductData product)
    {{
        productData = product;
        Refresh(productData);

        if (button != null)
        {{
            button.onClick.RemoveAllListeners();
            button.onClick.AddListener(OnClickProductBtn);
        }}
    }}

    public void Refresh(ProductData product)
    {{
        productData = product;

        if (nameText != null)
        {{
            nameText.text = product.name;
        }}

        if (priceText != null)
        {{
            priceText.text = product.price;
        }}

        if (countText != null)
        {{
            countText.text = product.count;
        }}

        if (productImage == null)
        {{
            return;
        }}

        Sprite sprite = Resources.Load<Sprite>(product.image);

        if (sprite != null)
        {{
            productImage.sprite = sprite;
        }}
        else
        {{
            Debug.LogWarning("{MSG["product_image"]}" + product.image);
        }}
    }}
    #endregion

    #region {R_BTN}
    void OnClickProductBtn()
    {{
        if (VendingMachineManager.Me == null)
        {{
            return;
        }}

        VendingMachineManager.Me.PurchaseProduct(productData, this);
    }}
    #endregion
}}
''')

write(ROOT / "UI" / "BeverageItemUI.cs", f'''using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class BeverageItemUI : MonoBehaviour
{{
    public TextMeshProUGUI nameText;
    public Image productImage;
    public Button button;

    public string ProductName {{ get; private set; }}

    #region {R_DATA_SET}
    public void SetData(ProductData product)
    {{
        ProductName = product.name;

        if (nameText != null)
        {{
            nameText.text = product.name;
        }}

        if (productImage != null)
        {{
            Sprite sprite = Resources.Load<Sprite>(product.image);

            if (sprite != null)
            {{
                productImage.sprite = sprite;
            }}
            else
            {{
                Debug.LogWarning("{MSG["inventory_image"]}" + product.image);
            }}
        }}

        if (button != null)
        {{
            button.onClick.RemoveAllListeners();
            button.onClick.AddListener(OnClickBeverageBtn);
        }}
    }}
    #endregion

    #region {R_BTN}
    void OnClickBeverageBtn()
    {{
        if (VendingMachineManager.Me == null)
        {{
            return;
        }}

        VendingMachineManager.Me.ConsumeProduct(this);
    }}
    #endregion
}}
''')

write(ROOT / "Utill" / "MoneyUtil.cs", f'''using System.Text;

public static class MoneyUtil
{{
    #region {R_PARSE}
    public static int ParseNumber(string text)
    {{
        if (string.IsNullOrEmpty(text))
        {{
            return 0;
        }}

        StringBuilder numberText = new StringBuilder();

        foreach (char c in text)
        {{
            if (char.IsDigit(c))
            {{
                numberText.Append(c);
            }}
        }}

        int result = 0;
        int.TryParse(numberText.ToString(), out result);

        return result;
    }}
    #endregion

    #region {R_FORMAT}
    public static string ToMoneyString(int value)
    {{
        return "money : " + value.ToString("N0") + " won";
    }}

    public static string ToCountString(int value)
    {{
        return value.ToString() + " ea";
    }}
    #endregion
}}
''')

print("All scripts rewritten with UTF-8 BOM")
