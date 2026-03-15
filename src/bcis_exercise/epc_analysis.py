import polars as pl

def filter_epc_to_sample_postcodes(df_epc: pl.DataFrame, df_postcodes: pl.DataFrame) -> pl.DataFrame:
    filtered_df = df_epc.join(
        df_postcodes,
        left_on="POSTCODE",
        right_on="pcds",
        how="inner",
    )
    return filtered_df
