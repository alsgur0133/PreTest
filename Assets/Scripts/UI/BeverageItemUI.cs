using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class BeverageItemUI : MonoBehaviour
{
    public TextMeshProUGUI nameText;
    public Image productImage;
    public Button button;

    public string ProductName { get; private set; }

    #region 데이터 설정
    public void SetData(ProductData product)
    {
        ProductName = product.name;

        if (nameText != null)
        {
            nameText.text = product.name;
        }

        if (productImage != null)
        {
            Sprite sprite = Resources.Load<Sprite>(product.image);

            if (sprite != null)
            {
                productImage.sprite = sprite;
            }
            else
            {
                Debug.LogWarning("인벤토리 이미지를 찾을 수 없습니다: " + product.image);
            }
        }

        if (button != null)
        {
            button.onClick.RemoveAllListeners();
            button.onClick.AddListener(OnClickBeverageBtn);
        }
    }
    #endregion

    #region 버튼
    void OnClickBeverageBtn()
    {
        if (VendingMachineManager.Me == null)
        {
            return;
        }

        VendingMachineManager.Me.ConsumeProduct(this);
    }
    #endregion
}
