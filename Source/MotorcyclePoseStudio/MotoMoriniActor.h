#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "TimerManager.h"
#include "MotoMoriniActor.generated.h"

class USceneComponent;
class UStaticMeshComponent;
class USpotLightComponent;
class UInstancedStaticMeshComponent;

UCLASS(Blueprintable)
class MOTORCYCLEPOSESTUDIO_API AMotoMoriniActor : public AActor
{
    GENERATED_BODY()

public:
    AMotoMoriniActor();

    virtual void BeginPlay() override;

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Lights")
    void SetHeadlightMode(int32 Mode);

    UFUNCTION(BlueprintPure, Category="Motorcycle|Lights")
    int32 GetHeadlightMode() const { return HeadlightMode; }

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle|Lights")
    TObjectPtr<USpotLightComponent> HeadlightLowBeam;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle|Lights")
    TObjectPtr<USpotLightComponent> HeadlightHighBeam;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle|Lights")
    TObjectPtr<USpotLightComponent> LicensePlateLight;

private:
    int32 HeadlightMode = 0;

    bool bFrontBrakeLightActive = false;
    bool bRearBrakeLightActive = false;

    void UpdateTailLight();

    int32 IndicatorMode = 0;
    bool bIndicatorPhase = false;

    FTimerHandle IndicatorTimerHandle;

    void UpdateIndicators();
    void ToggleIndicatorPhase();

public:
    UFUNCTION(BlueprintCallable, Category="Motorcycle|Lights")
    void SetIndicatorMode(int32 Mode);

    UFUNCTION(BlueprintPure, Category="Motorcycle|Lights")
    int32 GetIndicatorMode() const { return IndicatorMode; }

private:

public:

    virtual void OnConstruction(const FTransform& Transform) override;

private:
    void UpdateChain(double RearAngleDegrees);

public:


    UFUNCTION(BlueprintCallable, Category="Motorcycle|Steering")
    void SetSteeringAngle(float AngleDegrees);

    UFUNCTION(BlueprintPure, Category="Motorcycle|Steering")
    float GetSteeringAngle() const { return SteeringAngleDegrees; }

private:
    float SteeringAngleDegrees = 0.0f;

    float FrontWheelAngleDegrees = 0.0f;
    float FrontSuspensionCompressionMm = 0.0f;
    float RearWheelAngleDegrees = 0.0f;

public:
    UFUNCTION(BlueprintCallable, Category="Motorcycle|Drivetrain")
    void SetFrontWheelAngle(float AngleDegrees);

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Suspension")
    void SetFrontSuspensionCompression(float CompressionMm);

    UFUNCTION(BlueprintPure, Category="Motorcycle|Suspension")
    float GetFrontSuspensionCompression() const
    {
        return FrontSuspensionCompressionMm;
    }

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Drivetrain")
    void SetRearWheelAngle(float AngleDegrees);

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Drivetrain")
    void UpdateWheelAnimation(float SpeedCmPerSecond, float DeltaSeconds);

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Engine")
    void UpdateEngineSimulation(
        float SpeedCmPerSecond,
        int32 CurrentGear,
        float ThrottleProgress,
        float ClutchProgress,
        float DeltaSeconds);

    UFUNCTION(BlueprintPure, Category="Motorcycle|Engine")
    float GetEngineRPM() const { return EngineRPM; }

    UFUNCTION(BlueprintPure, Category="Motorcycle|Engine")
    float GetFullThrottleTorqueNm() const;

    UFUNCTION(BlueprintPure, Category="Motorcycle|Engine")
    float GetEngineTorqueNm() const;

    UFUNCTION(BlueprintPure, Category="Motorcycle|Engine")
    float GetEnginePowerKW() const;

    UFUNCTION(BlueprintPure, Category="Motorcycle|Engine")
    float GetTransmissionRPM() const { return TransmissionRPM; }

private:
    float EngineRPM = 1500.0f;
    float TransmissionRPM = 0.0f;
    float EngineThrottle = 0.0f;
public:

    UFUNCTION(BlueprintPure, Category="Motorcycle|Drivetrain")
    float GetFrontWheelAngle() const { return FrontWheelAngleDegrees; }

    UFUNCTION(BlueprintPure, Category="Motorcycle|Drivetrain")
    float GetRearWheelAngle() const { return RearWheelAngleDegrees; }

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Suspension")
    void SetRearSwingarmAngle(float AngleDegrees);

    UFUNCTION(BlueprintCallable, Category = "Motorcycle|Controls")
    void SetClutchProgress(float Progress);

    UFUNCTION(BlueprintCallable, Category = "Motorcycle|Controls")
    void SetThrottleProgress(float Progress);

    UFUNCTION(BlueprintCallable, Category = "Motorcycle|Controls")
    void SetFrontBrakeProgress(float Progress);

    UFUNCTION(BlueprintCallable, Category = "Motorcycle|Controls")
    void SetRearBrakeProgress(float Progress);

    UFUNCTION(BlueprintCallable, Category = "Motorcycle|Controls")
    void SetGearShiftProgress(float Progress);

    UFUNCTION(BlueprintCallable, Category="Motorcycle|Controls")
    void UpdateGearShiftAnimation(int32 CurrentGear, float DeltaSeconds);

private:
    bool bGearAnimationInitialized = false;
    int32 PreviousAnimationGear = 0;
    float GearAnimationTimeRemaining = 0.0f;

public:

    UFUNCTION(BlueprintPure, Category="Motorcycle|Suspension")
    float GetRearSwingarmAngle() const { return RearSwingarmAngleDegrees; }

    UFUNCTION(BlueprintPure, Category="Motorcycle|Suspension")
    float GetRearShockCompression() const { return RearShockCompressionMm; }

private:

    float RearSwingarmAngleDegrees = 0.0f;
    float RearShockCompressionMm = 0.0f;



public:

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<USceneComponent> MotorcycleRoot;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> Chassis;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontSprocket;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> GearShiftLever;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> PassengerFootpeg_L;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> PassengerFootpeg_R;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> RearBrakePedal;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> RearIndicator_L;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> RearIndicator_R;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> RearSwingarm;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> SideStand;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> SideStandSpring;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> Steering;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> TailLightLens;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> ClutchLever;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> DashboardScreen;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontBrakeLever;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontIndicator_L;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontIndicator_R;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontSuspension;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> HeadlightLens;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> RearWheel;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> ShockAxis;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> ShockSpring;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> ThrottleGrip;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UStaticMeshComponent> FrontWheel;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UInstancedStaticMeshComponent> ChainInnerPlate;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UInstancedStaticMeshComponent> ChainOuterPlate;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UInstancedStaticMeshComponent> ChainPin;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UInstancedStaticMeshComponent> ChainRoller;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Motorcycle")
    TObjectPtr<UInstancedStaticMeshComponent> ChainSeal;

};
