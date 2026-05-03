def write_predictions(output_path, test_pairs, predictions):
    with open(output_path, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for (user_id, bus_id), raw_pred in zip(test_pairs, predictions):
            clipped = max(1.0, min(5.0, float(raw_pred)))
            f.write(f"{user_id},{bus_id},{clipped}\n")


write_predictions(out_file, test_pairs, predicted)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
