    )
    st.plotly_chart(fig_mapa, use_container_width=True)

    # -------------------------------------------------------------
    # MAPA GLOBAL
    # -------------------------------------------------------------

    st.subheader("🌍 Actividad sísmica global — últimas 24 horas")

    if not eventos_dia.empty:
        fig_global = px.scatter_geo(
            eventos_dia,
            lat="Latitud",
            lon="Longitud",
            color="Magnitud",
            size="Magnitud",
            hover_name="Ubicación",
            hover_data={
                "Magnitud": ":.2f",
                "Profundidad (km)": ":.1f",
                "Fecha y hora": True,
            },
            color_continuous_scale="YlOrRd",
            projection="natural earth",
        )
        fig_global.update_layout(
            template="plotly_dark",
            height=480,
            paper_bgcolor="#080d16",
            geo=dict(
                bgcolor="#080d16",
                showland=True,
                landcolor="#182538",
                showocean=True,
                oceancolor="#0b1422",
                showcountries=True,
                countrycolor="#34445a",
            ),
            margin=dict(l=0, r=0, t=10, b=0),
        )
        st.plotly_chart(fig_global, use_container_width=True)
    else:
        st.info("No hay datos globales disponibles en este momento.")

    # -------------------------------------------------------------
    # TABLA DE EVENTOS E HISTORIAL
    # -------------------------------------------------------------

    col_local, col_global = st.columns(2)

    with col_local:
        st.subheader("📋 Eventos cercanos")
        if not eventos_locales.empty:
            st.dataframe(
                eventos_locales[
                    [
                        "Fecha y hora",
                        "Magnitud",
                        "Ubicación",
                        "Distancia (km)",
                        "Profundidad (km)",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.write("No hay eventos cercanos reportados.")

    with col_global:
        st.subheader("🛑 Últimos eventos globales")
        if not eventos_dia.empty:
            st.dataframe(
                eventos_dia.sort_values(
                    "Timestamp", ascending=False
                ).head(10)[
                    [
                        "Fecha y hora",
                        "Magnitud",
                        "Ubicación",
                        "Profundidad (km)",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.write("No hay eventos globales disponibles.")

    st.subheader("🗂️ Historial de alertas")
    if st.session_state["historial"]:
        st.dataframe(
            pd.DataFrame(st.session_state["historial"]),
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.caption("Todavía no se han registrado alertas que superen el umbral.")


panel_monitoreo()

st.divider()
st.caption(
    "Fuente: USGS Earthquake Hazards Program. "
    "Los reportes pueden actualizarse o revisarse después de su publicación. "
    "Esta aplicación es informativa y no sustituye los sistemas oficiales "
    "de alerta sísmica ni los instrumentos sismológicos."
)
