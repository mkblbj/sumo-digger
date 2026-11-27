"""买房详情页「特徴ピックアップ」标签原样输出到 amenities.pickup_tags。

2026-11-27 客户反馈：买卖一户建和公寓塔楼的配套设施一项都没匹配上。
买房详情页没有租房页的「部屋の特徴・設備」区块（#bkdt-option），amenities.facilities 恒为空；
浴室乾燥機、宅配ボックス 这类设备只出现在「特徴ピックアップ」里。日宜找房用这份标签匹配配套设施，
所以标签要逐条原样给出，不能并进 amenities.facilities（那份会被拼进物件介绍）。
"""

from tests.test_buy_page_noise_and_orientation import (
    CHUKO_IKKODATE_URL, MS_CHUKO_URL, _pickup_script, _pickup_section, _scrape_html, _with_extra,
)


def test_condo_pickup_tags_from_page_script_keep_each_tag_whole():
    # 线上页面走页面脚本 tokuchoPickupList；标签里自带的「/」不能把一条拆成两条
    tags = ['システムキッチン', '浴室乾燥機', 'BELS/省エネ基準適合認定書あり', 'スーパー 徒歩10分以内', '駐輪場']
    _, data = _scrape_html(_with_extra('ms_chuko.html', _pickup_script(tags)), MS_CHUKO_URL)

    assert data['amenities.pickup_tags'] == tags
    assert data['amenities.facilities'] == []  # 设备清单照旧为空，标签不混进去


def test_house_pickup_tags_from_section_text():
    tags = ['温水洗浄便座', '宅配ボックス', '南向き']
    _, data = _scrape_html(_with_extra('chukoikkodate.html', _pickup_section(tags)), CHUKO_IKKODATE_URL)

    assert data['amenities.pickup_tags'] == tags


def test_section_text_keeps_slash_inside_a_tag():
    # 正文里标签之间是「换行/空格 + / + 换行/空格」，标签自带的「/」两侧没有空白
    tags = ['システムキッチン', 'BELS/省エネ基準適合認定書あり', '南向き']
    _, data = _scrape_html(_with_extra('chukoikkodate.html', _pickup_section(tags)), CHUKO_IKKODATE_URL)

    assert data['amenities.pickup_tags'] == tags


def test_pickup_tags_empty_when_page_has_none():
    _, data = _scrape_html(_with_extra('ms_chuko.html'), MS_CHUKO_URL)

    assert data['amenities.pickup_tags'] == []
