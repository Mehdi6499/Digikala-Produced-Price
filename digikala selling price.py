import requests

url = input("Address kala ra vared konid: ")

if 'dkp-' not in url:
    print("Link Eshtebah !!!")

else:
    try:
        id = url.split('dkp-')[1].split('/')[0]

        api = f"https://api.digikala.com/v2/product/{id}/"

        r = requests.get(api)

        data = r.json()
        # data.keys()   -> ['status', 'data']
        # data['data'].keys()   -> ['product', 'data_layer', 'seo', 'intrack', 'landing_touchpoint', 'dynamic_touch_points', 'promotion_banner', 'bigdata_tracker_data', 'dynamic_pdp_carousel', 'dk_service']
        # data['data']['product'].keys()   ->  ['id', 'title_fa', 'title_en', 'url', 'status', 'has_quick_view', 'data_layer', 'product_type', 'test_title_fa', 'test_title_en', 'digiplus', 'images', 'rating', 'colors', 'default_variant', 'properties', 'badges', 'has_true_to_size', 'product_badges', 'videos', 'category', 'brand', 'review', 'pros_and_cons', 'suggestion', 'variants', 'second_default_variant', 'questions_count', 'comments_count', 'comments_overview', 'breadcrumb', 'has_size_guide', 'specifications', 'expert_reviews', 'meta', 'last_comments', 'last_questions', 'tags', 'digify_touchpoint', 'show_type', 'has_offline_shop_stock', 'st_cmp_tacker']
        # data['data']['product']['default_variant'].keys()   ->  ['id', 'lead_time', 'rank', 'rate', 'statistics', 'status', 'properties', 'digiplus', 'warranty', 'themes', 'color', 'seller', 'digiclub', 'insurance', 'price', 'shipment_methods', 'has_importer_price', 'manufacture_price_not_exist', 'has_best_price_in_last_month', 'buy_box_notices', 'variant_badges']
        # data['data']['product']['default_variant']['price'].keys()   ->  ['selling_price', 'rrp_price', 'order_limit', 'is_incredible', 'is_promotion', 'is_locked_for_digiplus', 'bnpl_active', 'marketable_stock', 'discount_percent', 'is_plus_early_access', 'min_order_limit']
        # data['data']['product']['default_variant']['price']['selling_price']  ->  229379000     #if .keys() in end line -> error
        price = data['data']['product']['default_variant']['price']['selling_price']

        print('-'*50)
        print(data['data']['product']['title_fa'])
        price = price // 10
        print(f"Price: {price:,} Toman")  # {price}->22937000 , {price:,}->22,937,000
        print('-' * 50)
    except : print("gheymat yaft nashod!!!")

