using System;
using UnityEngine;

public class DataParsing : MonoBehaviour
{
    string machineId;
    string status;
    ProductData[] products;

    public string MachineId => machineId;
    public string Status => status;
    public ProductData[] Products => products;

    public bool IsActive =>
        string.Equals(status, "active", StringComparison.OrdinalIgnoreCase);

    #region 시작
    void Awake()
    {
        LoadItemsJson();
    }
    #endregion

    #region JSON 로드
    void LoadItemsJson()
    {
        TextAsset jsonFile = Resources.Load<TextAsset>("Items");

        if (jsonFile == null)
        {
            Debug.LogError("Items.json 파일을 찾을 수 없습니다. 경로: Assets/Resources/Items.json");
            return;
        }

        string json = jsonFile.text;
        if (!string.IsNullOrEmpty(json) && json[0] == '\uFEFF')
        {
            json = json.Substring(1);
        }

        ItemsJsonRoot data = JsonUtility.FromJson<ItemsJsonRoot>(json);
        if (data == null)
        {
            Debug.LogError("Items.json 파싱에 실패했습니다.");
            return;
        }

        machineId = data.machineId;
        status = data.status;

        if (string.IsNullOrEmpty(machineId))
        {
            machineId = JsonFieldReader.ReadString(json, "machineId");
        }

        if (string.IsNullOrEmpty(machineId))
        {
            machineId = JsonFieldReader.ReadString(json, "machineid");
        }

        if (string.IsNullOrEmpty(status))
        {
            status = JsonFieldReader.ReadString(json, "status");
        }

        if (data.products == null || data.products.Length == 0)
        {
            products = Array.Empty<ProductData>();
            return;
        }

        products = new ProductData[data.products.Length];
        for (int i = 0; i < data.products.Length; i++)
        {
            ProductJson source = data.products[i];
            products[i] = new ProductData
            {
                name = source.name,
                price = source.price.ToString("N0") + " Won",
                count = source.stock.ToString() + " ea",
                image = source.name
            };
        }
    }
    #endregion
}

#region JSON 유틸
public static class JsonFieldReader
{
    public static string ReadString(string json, string fieldName)
    {
        if (string.IsNullOrEmpty(json) || string.IsNullOrEmpty(fieldName))
        {
            return string.Empty;
        }

        string key = "\"" + fieldName + "\"";
        int keyIndex = json.IndexOf(key, StringComparison.Ordinal);
        if (keyIndex < 0)
        {
            return string.Empty;
        }

        int colonIndex = json.IndexOf(':', keyIndex + key.Length);
        if (colonIndex < 0)
        {
            return string.Empty;
        }

        int firstQuote = json.IndexOf('"', colonIndex + 1);
        if (firstQuote < 0)
        {
            return string.Empty;
        }

        int secondQuote = json.IndexOf('"', firstQuote + 1);
        if (secondQuote < 0)
        {
            return string.Empty;
        }

        return json.Substring(firstQuote + 1, secondQuote - firstQuote - 1);
    }
}
#endregion

#region 데이터 클래스
[Serializable]
public class ItemsJsonRoot
{
    public string machineId;
    public string status;
    public ProductJson[] products;
}

[Serializable]
public class ProductJson
{
    public int id;
    public string name;
    public int price;
    public int stock;
    public string type;
    public string imageUrl;
}

[Serializable]
public class ProductData
{
    public string name;
    public string price;
    public string count;
    public string image;
}
#endregion
