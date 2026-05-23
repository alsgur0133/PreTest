using System.Text;

public static class MoneyUtil
{
    #region 파싱
    public static int ParseNumber(string text)
    {
        if (string.IsNullOrEmpty(text))
        {
            return 0;
        }

        StringBuilder numberText = new StringBuilder();

        foreach (char c in text)
        {
            if (char.IsDigit(c))
            {
                numberText.Append(c);
            }
        }

        int result = 0;
        int.TryParse(numberText.ToString(), out result);

        return result;
    }
    #endregion

    #region
    public static string ToMoneyString(int value)
    {
        return "money : " + value.ToString("N0") + " won";
    }

    public static string ToCountString(int value)
    {
        return value.ToString() + " ea";
    }
    #endregion
}
