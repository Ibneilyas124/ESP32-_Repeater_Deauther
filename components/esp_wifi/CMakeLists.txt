idf_component_register()

# Force-link patched libnet80211.a from this component
target_link_libraries(${COMPONENT_LIB} INTERFACE
    "-L${CMAKE_CURRENT_LIST_DIR}/lib/esp32"
    "-lnet80211"
    "-lpp"
    "-lcore"
    "-lmesh"
    "-lwpa_supplicant"
)
