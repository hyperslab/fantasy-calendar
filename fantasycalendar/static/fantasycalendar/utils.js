function applyAestheticConfig(aestheticConfig) {
    document.documentElement.style.setProperty("--page_header_back_color", aestheticConfig.page_header_back_color);
    document.documentElement.style.setProperty("--page_header_text_color", aestheticConfig.page_header_text_color);
    document.documentElement.style.setProperty("--page_body_back_color", aestheticConfig.page_body_back_color);
    document.documentElement.style.setProperty("--page_body_header_text_color", aestheticConfig.page_body_header_text_color);
    document.documentElement.style.setProperty("--page_body_body_text_color", aestheticConfig.page_body_body_text_color);
    document.documentElement.style.setProperty("--page_body_header_link_color", aestheticConfig.page_body_header_link_color);
    document.documentElement.style.setProperty("--page_body_body_link_color", aestheticConfig.page_body_body_link_color);
    document.documentElement.style.setProperty("--calendar_back_color", aestheticConfig.calendar_back_color);
    document.documentElement.style.setProperty("--calendar_label_back_color", aestheticConfig.calendar_label_back_color);
    document.documentElement.style.setProperty("--calendar_label_text_color", aestheticConfig.calendar_label_text_color);
    document.documentElement.style.setProperty("--calendar_label_link_color", aestheticConfig.calendar_label_link_color);
    document.documentElement.style.setProperty("--calendar_item_back_color", aestheticConfig.calendar_item_back_color);
    document.documentElement.style.setProperty("--calendar_item_header_text_color", aestheticConfig.calendar_item_header_text_color);
    document.documentElement.style.setProperty("--calendar_item_body_text_color", aestheticConfig.calendar_item_body_text_color);
    document.documentElement.style.setProperty("--calendar_loading_icon_color", aestheticConfig.calendar_loading_icon_color);
}