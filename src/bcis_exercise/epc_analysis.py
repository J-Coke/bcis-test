import polars as pl

def filter_epc_to_sample_postcodes(df_epc: pl.DataFrame, df_postcodes: pl.DataFrame) -> pl.DataFrame:
    """Filters to only include EPC records with postcode present in postcode data"""
    filtered_df = df_epc.join(
        df_postcodes,
        left_on="POSTCODE",
        right_on="pcds",
        how="inner",
    )
    return filtered_df

def get_top_outcodes_by_epc_count(filtered_epc: pl.DataFrame) -> pl.DataFrame:
    """Return the 10 outcodes with the highest number of EPC records."""
    return (
        filtered_epc
        .with_columns(
            pl.col("POSTCODE").str.split(" ").list.first().alias("outcode")
        )
        .group_by("outcode")
        .len(name="epc_record_count")
        .sort("epc_record_count", descending=True)
        .head(10)
    )

def get_valid_habitable_room_records(filtered_epc: pl.DataFrame) -> pl.DataFrame:
    df_with_valid_rooms = filtered_epc.filter(
        pl.col("NUMBER_HABITABLE_ROOMS").is_not_null()
        & (pl.col("NUMBER_HABITABLE_ROOMS") > 0)
    )
    return df_with_valid_rooms