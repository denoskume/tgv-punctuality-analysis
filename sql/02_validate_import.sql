CREATE OR REPLACE VIEW public.vw_tgv_monthly_reporting AS
SELECT
    date,
    EXTRACT(YEAR FROM date)::INTEGER AS year,
    EXTRACT(MONTH FROM date)::INTEGER AS month,
    service,
    gare_depart,
    gare_arrivee,
    nb_train_prevu AS scheduled_trains,
    nb_annulation AS cancelled_trains,
    nb_train_prevu - nb_annulation AS operated_trains,
    nb_train_depart_retard AS late_departures,
    nb_train_retard_arrivee AS late_arrivals,
    retard_moyen_depart AS avg_departure_delay,
    retard_moyen_arrivee AS avg_arrival_delay
FROM public.tgv_monthly;