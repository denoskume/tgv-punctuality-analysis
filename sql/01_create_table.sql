CREATE TABLE IF NOT EXISTS public.tgv_monthly (
    date DATE PRIMARY KEY,
    service TEXT,
    gare_depart TEXT,
    gare_arrivee TEXT,
    duree_moyenne INTEGER,
    nb_train_prevu INTEGER,
    nb_annulation INTEGER,
    nb_train_depart_retard INTEGER,
    retard_moyen_depart NUMERIC,
    nb_train_retard_arrivee INTEGER,
    retard_moyen_arrivee NUMERIC,
    prct_cause_externe NUMERIC,
    prct_cause_infra NUMERIC,
    prct_cause_gestion_trafic NUMERIC,
    prct_cause_materiel_roulant NUMERIC,
    prct_cause_gestion_gare NUMERIC,
    prct_cause_prise_en_charge_voyageurs NUMERIC,

    CONSTRAINT chk_scheduled_nonnegative
        CHECK (nb_train_prevu >= 0),

    CONSTRAINT chk_cancellations_valid
        CHECK (nb_annulation >= 0
               AND nb_annulation <= nb_train_prevu),

    CONSTRAINT chk_departure_delays_nonnegative
        CHECK (nb_train_depart_retard >= 0),

    CONSTRAINT chk_arrival_delays_valid
        CHECK (nb_train_retard_arrivee >= 0
               AND nb_train_retard_arrivee <= nb_train_prevu - nb_annulation)
);
