import polars as pl

def filter_epc_to_sample_postcodes(df_epc: pl.DataFrame, df_postcodes: pl.DataFrame) -> pl.DataFrame:
    """Filters to only include EPC records with postcode present in postcode data"""
    return df_epc.join(
        df_postcodes,
        left_on="POSTCODE",
        right_on="pcds",
        how="inner",
    )

def add_outcode_column(df: pl.DataFrame) -> pl.DataFrame:
    """Adds an outcode column derived from the initial part of the postcode"""
    return df.with_columns(
            pl.col("POSTCODE").str.split(" ").list.first().alias("outcode")
        )
    

def get_top_outcodes_by_epc_count(filtered_epc: pl.DataFrame) -> pl.DataFrame:
    """Return the 10 outcodes with the highest number of EPC records."""
    return (
        filtered_epc
        .group_by("outcode")
        .len(name="epc_record_count")
        .sort("epc_record_count", descending=True)
        .head(10)
    )

def filter_valid_habitable_room_records(filtered_epc: pl.DataFrame) -> pl.DataFrame:
    """Filters dataframe to exclude records with a habitable room value of null or zero"""
    return filtered_epc.filter(
        pl.col("NUMBER_HABITABLE_ROOMS").is_not_null()
        & (pl.col("NUMBER_HABITABLE_ROOMS") > 0)
    )

def get_top_outcodes_by_median_rooms(df: pl.DataFrame) -> pl.DataFrame:
    """Adds aggregated columns showing median rooms and count of records for each valid outcode and returns top ten by median number of rooms"""
    return (
        df.group_by("outcode")
        .agg(
            pl.col("NUMBER_HABITABLE_ROOMS").median().alias("median_habitable_rooms"),
            pl.len().alias("record_count"),
        )
        .filter(pl.col("record_count") >= 10)
        .sort("median_habitable_rooms", descending=True)
        .head(10)
    )