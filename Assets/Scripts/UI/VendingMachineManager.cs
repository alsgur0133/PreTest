using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class VendingMachineManager : MonoBehaviour
{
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

    #region 시작
    void Awake()
    {
        Me = this;
    }

    public void Start()
    {
        if (scrollLog == null && logContent != null)
        {
            scrollLog = logContent.GetComponentInParent<ScrollRect>();
        }

        if (btnEarn100 != null)
        {
            btnEarn100.onClick.AddListener(OnClickEarn100Btn);
        }

        if (btnEarn1000 != null)
        {
            btnEarn1000.onClick.AddListener(OnClickEarn1000Btn);
        }

        InitMachine();
        CreateProductItems();
        RefreshMoneyUI();
    }
    #endregion

    #region 자판기 초기화
    void InitMachine()
    {
        if (dataParsing == null)
        {
            Debug.LogError("DataParsing이 연결되지 않았습니다.");
            return;
        }

        activeCh = dataParsing.IsActive;

        if (txtId != null)
        {
            txtId.text = dataParsing.MachineId;
        }

        if (imgPowerLight != null)
        {
            imgPowerLight.color = activeCh
                ? new Color32(0, 255, 0, 255)
                : new Color32(255, 0, 0, 255);
        }

        WriteLog("자판기 초기화 완료 (ID: " + dataParsing.MachineId + ", 상태: " + dataParsing.Status + ")");

        if (!activeCh)
        {
            WriteLog("자판기가 Inactive 상태입니다. 구매 및 재화 획득이 제한됩니다.");
        }
    }

    void CreateProductItems()
    {
        if (dataParsing == null || productContent == null || productItemPrefab == null)
        {
            Debug.LogError("상품 목록 초기화에 필요한 참조가 연결되지 않았습니다.");
            return;
        }

        ProductData[] productList = dataParsing.Products;
        if (productList == null)
        {
            Debug.LogError("상품 데이터가 없습니다.");
            return;
        }

        foreach (ProductData product in productList)
        {
            GameObject itemObj = Instantiate(productItemPrefab, productContent);
            ProductItemUI itemUI = itemObj.GetComponent<ProductItemUI>();

            if (itemUI == null)
            {
                Debug.LogError("상품 프리팹에 ProductItemUI가 없습니다.");
                continue;
            }

            itemUI.SetData(product);
        }
    }
    #endregion

    #region 재화 획득
    public void OnClickEarn100Btn()
    {
        AddMoney(100);
    }

    public void OnClickEarn1000Btn()
    {
        AddMoney(1000);
    }

    public void AddMoney(int amount)
    {
        if (IsInactive("재화 획득"))
        {
            return;
        }

        int beforeMoney = currentMoney;
        currentMoney = Mathf.Min(currentMoney + amount, maxMoney);
        RefreshMoneyUI();

        if (beforeMoney == currentMoney)
        {
            WriteLog("재화 획득 실패: 최대 보유 금액은 " + maxMoney.ToString("N0") + "원입니다.");
            return;
        }

        WriteLog("재화 획득: +" + amount.ToString("N0") + "원 / " + MoneyUtil.ToMoneyString(currentMoney));
    }
    #endregion

    #region 상품 구매
    public void PurchaseProduct(ProductData product, ProductItemUI itemUI)
    {
        if (IsInactive("상품 구매"))
        {
            return;
        }

        int price = MoneyUtil.ParseNumber(product.price);
        int count = MoneyUtil.ParseNumber(product.count);

        if (count <= 0)
        {
            WriteLog("구매 실패: '" + product.name + "' 재고 부족");
            return;
        }

        if (currentMoney < price)
        {
            WriteLog("구매 실패: '" + product.name + "' 잔액 부족 (필요: " + product.price + ")");
            return;
        }

        currentMoney -= price;
        RefreshMoneyUI();

        count--;
        product.count = MoneyUtil.ToCountString(count);
        itemUI.Refresh(product);
        AddInventoryItem(product);

        WriteLog("상품 구매: '" + product.name + "' / " + MoneyUtil.ToMoneyString(currentMoney));
    }
    #endregion

    #region 인벤토리
    void AddInventoryItem(ProductData product)
    {
        GameObject beverageObj = Instantiate(beveragePrefab, inventoryContent);
        BeverageItemUI beverageUI = beverageObj.GetComponent<BeverageItemUI>();

        if (beverageUI == null)
        {
            Debug.LogError("Beverage 프리팹에 BeverageItemUI가 없습니다.");
            return;
        }

        beverageUI.SetData(product);
    }

    public void ConsumeProduct(BeverageItemUI beverageItem)
    {
        if (IsInactive("음료 소비"))
        {
            return;
        }

        WriteLog("음료 소비: '" + beverageItem.ProductName + "'");
        beverageItem.gameObject.SetActive(false);
    }
    #endregion

    #region UI 갱신
    void RefreshMoneyUI()
    {
        if (txtCurrentMoney != null)
        {
            txtCurrentMoney.text = MoneyUtil.ToMoneyString(currentMoney);
        }
    }

    bool IsInactive(string actionName)
    {
        if (activeCh)
        {
            return false;
        }

        WriteLog("Inactive 상태: '" + actionName + "' 작업이 취소되었습니다.");
        return true;
    }
    #endregion

    #region 로그
    void WriteLog(string message)
    {
        if (logContent == null || logEntryPrefab == null)
        {
            Debug.Log("[LOG] " + message);
            return;
        }

        TextMeshProUGUI entry = Instantiate(logEntryPrefab, logContent);
        entry.text = message;
        entry.gameObject.SetActive(true);

        if (!logScrollCh)
        {
            logScrollCh = true;
            StartCoroutine(ScrollLogToBottomNextFrame());
        }
    }

    IEnumerator ScrollLogToBottomNextFrame()
    {
        yield return null;

        if (scrollLog == null && logContent != null)
        {
            scrollLog = logContent.GetComponentInParent<ScrollRect>();
        }

        if (logContent is RectTransform contentRect)
        {
            LayoutRebuilder.ForceRebuildLayoutImmediate(contentRect);
        }

        Canvas.ForceUpdateCanvases();

        if (scrollLog != null)
        {
            scrollLog.verticalNormalizedPosition = 0f;
        }

        logScrollCh = false;
    }
    #endregion
}
