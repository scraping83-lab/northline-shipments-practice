# northline-shipments

Northline Freight books every parcel of the day in `data/shipments.csv` (tracking number, carrier code, service, status, weight in kg, date). The operations dashboard is rendered from that file by `scripts/build_shipments.py` into `templates/shipments.html` (the brand page with the KPI strip, the sortable table and the status filter) and published as a static site from this repository.

Last month two parcels went out under the same tracking number and a 190 kg pallet was booked as a standard parcel, which the carrier refused at the depot. From now on no log change merges unless every tracking number is unique, every weight is between 0.1 and 70 kg, and every carrier and service code is one Northline actually uses. The dashboard is rebuilt from the file on every change.
