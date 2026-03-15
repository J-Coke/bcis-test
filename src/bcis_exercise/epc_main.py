import polars as pl
from src.bcis_exercise.epc_analysis import filter_epc_to_sample_postcodes


def epc_main() -> None:
    df_postcodes = pl.read_csv("postcodes_100k.csv").select("pcds")
    df_epc = pl.read_csv("epc_subset.csv").select("POSTCODE")

    filtered_df = filter_epc_to_sample_postcodes(df_epc, df_postcodes)

    top_outcodes = get_top_outcodes_by_epc_count(filtered_df)

    print(f"Part 1: Top outcode by EPC record count: {top_outcodes}")


if __name__ == "__main__":
    epc_main()