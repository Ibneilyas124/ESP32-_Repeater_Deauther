# Override IDF's esp_wifi component to use patched libnet80211.a
idf_component_register()
target_link_libraries(${COMPONENT_LIB} INTERFACE
    "-L${CMAKE_CURRENT_LIST_DIR}/lib/esp32"
    "-lnet80211"
)
