import polars as pl
from src.bcis_exercise.epc_analysis import filter_epc_to_sample_postcodes


def epc_main() -> None:
    df_postcodes = pl.read_csv("postcodes_100k.csv").select("pcds")
    df_epc = pl.read_csv("epc_subset.csv").select("POSTCODE")

    filtered_df = filter_epc_to_sample_postcodes(df_epc, df_postcodes)

    print(f"Postcodes: {df_postcodes.head()}")
    print(f"EPC: {df_epc.head()}")
    print(f"Filtered: {filtered_df}")


if __name__ == "__main__":
    epc_main()