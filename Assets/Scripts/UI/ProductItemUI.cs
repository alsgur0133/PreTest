using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ProductItemUI : MonoBehaviour
{
    public TextMeshProUGUI nameText;
    public TextMeshProUGUI priceText;
    public TextMeshProUGUI countText;
    public Image productImage;
    public Button button;

    ProductData productData;

    #region 데이터 설정
    public void SetData(ProductData product)
    {
        productData = product;
        Refresh(productData);

        if (button != null)
        {
            button.onClick.RemoveAllListeners();
            button.onClick.AddListener(OnClickProductBtn);
        }
    }

    public void Refresh(ProductData product)
    {
        productData = product;

        if (nameText != null)
        {
            nameText.text = product.name;
        }

        if (priceText != null)
        {
            priceText.text = product.price;
        }

        if (countText != null)
        {
            countText.text = product.count;
        }

        if (productImage == null)
        {
            return;
        }

        Sprite sprite = Resources.Load<Sprite>(product.image);

        if (sprite != null)
        {
            productImage.sprite = sprite;
        }
        else
        {
            Debug.LogWarning("상품 이미지를 찾을 수 없습니다: " + product.image);
        }
    }
    #endregion

    #region 버튼
    void OnClickProductBtn()
    {
        if (VendingMachineManager.Me == null)
        {
            return;
        }

        VendingMachineManager.Me.PurchaseProduct(productData, this);
    }
    #endregion
}
