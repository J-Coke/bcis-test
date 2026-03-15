import polars as pl
from src.bcis_exercise.epc_analysis import (
    filter_epc_to_sample_postcodes,
    add_outcode_column,
    get_top_outcodes_by_epc_count,
    filter_valid_habitable_room_records,
    get_top_outcodes_by_median_rooms
    )


def epc_main() -> None:
    df_postcodes = pl.read_csv("postcodes_100k.csv").select("pcds")
    df_epc = pl.read_csv("epc_subset.csv").select("POSTCODE", "NUMBER_HABITABLE_ROOMS")

    filtered_epc = filter_epc_to_sample_postcodes(df_epc, df_postcodes)
    filtered_epc = add_outcode_column(filtered_epc)

    top_outcodes = get_top_outcodes_by_epc_count(filtered_epc)

    print(f"Part 1: Top outcode by EPC record count: {top_outcodes}")

    epc_records_with_valid_habitable_rooms = filter_valid_habitable_room_records(filtered_epc)
    
    median_rooms_for_outcodes_with_over_nine_records = get_top_outcodes_by_median_rooms(epc_records_with_valid_habitable_rooms)
    
    print(f"Part 2: Top outcodes by median number of rooms in eligible houses: {median_rooms_for_outcodes_with_over_nine_records}")

if __name__ == "__main__":
    epc_main()